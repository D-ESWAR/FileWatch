from pathlib import Path
from filewatch import (
    hash_file,
    build_snapshot,
    save_baseline,
    load_baseline,
    compare_snapshots
)

def test_hash_file(tmp_path):
    test_file = tmp_path / "sample.txt"

    test_file.write_text("Hello FileWatch")

    result = hash_file(test_file)

    assert isinstance(result, str)
    assert len(result) == 64

def test_build_snapshot_includes_nested_files(tmp_path):
    folder = tmp_path / "test_folder"
    nested_folder = folder / "documents"

    nested_folder.mkdir(parents=True)

    test_file = nested_folder / "report.txt"
    test_file.write_text("Nested folder testing")

    snapshot = build_snapshot(folder)

    assert "documents/report.txt" in snapshot
    assert len(snapshot) == 1

def test_save_and_load_baseline(tmp_path):
    baseline_path = tmp_path / "baseline.json"

    original_snapshot = {
        "file1.txt": "abc123",
        "documents/report.txt": "def456"
    }

    save_baseline(original_snapshot, baseline_path)

    loaded_snapshot = load_baseline(baseline_path)

    assert loaded_snapshot == original_snapshot


def test_compare_snapshots_detects_added_files():
    baseline = {
        "file1.txt": "hash1"
    }

    current = {
        "file1.txt": "hash1",
        "file2.txt": "hash2"
    }

    added, modified, deleted = compare_snapshots(baseline, current)

    assert added == {"file2.txt"}
    assert modified == set()
    assert deleted == set()


def test_compare_snapshots_detects_modified_files():
    baseline = {
        "file1.txt": "oldhash"
    }

    current = {
        "file1.txt": "newhash"
    }

    added, modified, deleted = compare_snapshots(baseline, current)

    assert added == set()
    assert modified == {"file1.txt"}
    assert deleted == set()


def test_compare_snapshots_detects_deleted_files():
    baseline = {
        "file1.txt": "hash1",
        "file2.txt": "hash2"
    }

    current = {
        "file1.txt": "hash1"
    }

    added, modified, deleted = compare_snapshots(baseline, current)

    assert added == set()
    assert modified == set()
    assert deleted == {"file2.txt"}

def test_compare_snapshots_detects_no_changes():
    baseline = {
        "file1.txt": "hash1",
        "documents/report.txt": "hash2"
    }

    current = {
        "file1.txt": "hash1",
        "documents/report.txt": "hash2"
    }

    added, modified, deleted = compare_snapshots(baseline, current)

    assert added == set()
    assert modified == set()
    assert deleted == set()
