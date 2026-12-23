"""Guards against the data errors that invalidated the first fairness analysis."""

import json

import pytest

from stress_test.data.essays import (
    assign_essay_split,
    check_no_leakage,
    drop_duplicate_texts,
    load_icnale,
    load_liang,
    load_wi_locness_essays,
    normalize_format,
)
from stress_test.data.schema import Record


def _icnale(tmp_path):
    we, ee = tmp_path / "we", tmp_path / "ee"
    we.mkdir()
    ee.mkdir()
    for region in ("CHN", "JPN"):
        for student in range(1, 21):
            for topic in ("PTJ0", "SMK0"):
                name = f"{region}_{topic}_{student:03d}_B1_1"
                (we / f"WE_{name}.txt").write_text(f"essay {name}", encoding="utf-8")
                if student <= 4:
                    (ee / f"W_{name}_ORIG.txt").write_text(f"essay {name}", encoding="utf-8")
                    (ee / f"W_{name}_EDIT.txt").write_text(f"edited {name}", encoding="utf-8")
    (we / "WE_ENS_PTJ0_001_XX_1.txt").write_text("native essay", encoding="utf-8")
    return load_icnale(we, ee)


def test_edited_essay_is_a_condition_of_its_original_not_a_second_document(tmp_path):
    originals, edited = _icnale(tmp_path)
    assert len(originals) == 2 * 20 * 2 + 1
    assert len({r.text for r in originals}) == len(originals)
    by_id = {r.doc_id: r for r in originals}
    assert len(edited) == 2 * 4 * 2
    assert all(by_id[e.doc_id].text.replace("essay", "edited") == e.text for e in edited)


def test_native_writers_keep_their_icnale_type(tmp_path):
    we, ee = tmp_path / "we", tmp_path / "ee"
    we.mkdir()
    ee.mkdir()
    for code in (1, 2, 3):
        (we / f"WE_ENS_PTJ0_00{code}_XX_{code}.txt").write_text(f"text {code}", encoding="utf-8")
    originals, _ = load_icnale(we, ee)
    assert [r.meta["native_type"] for r in originals] == ["student", "teacher", "other"]


def test_edited_file_pairs_even_when_prefixes_differ(tmp_path):
    we, ee = tmp_path / "we", tmp_path / "ee"
    we.mkdir()
    ee.mkdir()
    (we / "WE_CHN_PTJ0_001_B1_1.txt").write_text("text", encoding="utf-8")
    (ee / "EE_CHN_PTJ0_001_B1_1_ORIG.txt").write_text("text", encoding="utf-8")
    (ee / "W_CHN_PTJ0_001_B1_1_EDIT.txt").write_text("fixed", encoding="utf-8")
    _, edited = load_icnale(we, ee)
    assert [e.text for e in edited] == ["fixed"]


def test_no_writer_is_in_both_calibration_and_test(tmp_path):
    originals, _ = _icnale(tmp_path)
    split = assign_essay_split(originals, calib_writers_per_region=5)
    check_no_leakage(originals, split)
    sides = {}
    for r in originals:
        sides.setdefault(r.meta["writer_id"], set()).add(split[r.doc_id])
    assert all(len(s) == 1 for s in sides.values())
    calib = [r for r in originals if split[r.doc_id] == "calib"]
    assert len(calib) == 2 * 5 * 2
    assert not any(r.meta["has_pro_edit"] or r.meta["native"] for r in calib)


def test_leakage_check_catches_shared_text_and_shared_writer():
    a = Record("Same text.", 0, "a", "d", meta={"writer_id": "w1"})
    b = Record("same  text.", 0, "b", "d", meta={"writer_id": "w2"})
    c = Record("Other text.", 0, "c", "d", meta={"writer_id": "w1"})
    with pytest.raises(ValueError, match="text"):
        check_no_leakage([a, b], {"a": "calib", "b": "test"})
    with pytest.raises(ValueError, match="writer"):
        check_no_leakage([a, c], {"a": "calib", "c": "test"})
    check_no_leakage([a, c], {"a": "test", "c": "test"})


def test_drop_duplicates_keeps_training_copy():
    first = Record("Dup", 0, "test_doc", "d")
    second = Record("dup", 0, "train_doc", "d")
    kept = drop_duplicate_texts([first, second], {"train_doc": 0, "test_doc": 1})
    assert [r.doc_id for r in kept] == ["train_doc"]


def test_wi_and_locness_stay_separate_and_edits_use_raw_offsets(tmp_path):
    row = {"id": "1", "userid": "u", "cefr": "A2.i", "text": "\n She go home. ",
           "edits": [[0, [[6, 8, "goes"]]]]}
    (tmp_path / "A.train.json").write_text(json.dumps(row) + "\n", encoding="utf-8")
    native = {"id": "2", "cefr": "N", "text": "Native text.", "edits": []}
    (tmp_path / "N.dev.json").write_text(json.dumps(native) + "\n", encoding="utf-8")
    originals, edited = load_wi_locness_essays(tmp_path)
    assert {r.meta["corpus"] for r in originals} == {"wi", "locness"}
    assert edited[0].text == "She goes home."


def test_polished_toefl_is_an_edited_condition_not_clean_text(tmp_path):
    folders = {"TOEFL_real_91": "real", "TOEFL_gpt4polished_91": "polished",
               "HewlettStudentEssay_real_88": "hewlett", "CollegeEssay_real_70": "college"}
    for folder, word in folders.items():
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "data.json").write_text(
            json.dumps([{"document": f"{word} {i}"} for i in range(3)]), encoding="utf-8")
    originals, polished = load_liang(tmp_path)
    assert not any("polished" in r.text for r in originals)
    assert [p.doc_id for p in polished] == [r.doc_id for r in originals[:3]]


def test_normalize_format_removes_only_formatting():
    assert normalize_format("\u201cIt\u2019s\u201d  a\n\ntest\u2014ok.") == "\"It's\" a test\u2014ok."


def test_normalize_format_unifies_characters_the_grammar_tool_would_rewrite():
    assert normalize_format("I don\u00b4t know\uff0c really\u2026") == "I don't know, really..."
