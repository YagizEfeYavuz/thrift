import subprocess, sys, pathlib
S = pathlib.Path(__file__).parent.parent / "skills/thrift/scripts"


def run(script, inp="", *args):
    return subprocess.run([sys.executable, str(S / script), *args], input=inp,
                          capture_output=True, text=True, check=True).stdout


def test_trim_keeps_error_and_shrinks():
    log = "\n".join(f"line {i}" for i in range(5000))
    lines = log.split("\n"); lines[2500] = "FATAL error: boom"
    out = run("trim.py", "\n".join(lines))
    assert "FATAL error: boom" in out and len(out.splitlines()) < 70


def test_trim_collapses_repeats():
    assert "(x100)" in run("trim.py", "same\n" * 100)


def test_repomap(tmp_path):
    (tmp_path / "a.py").write_text("def foo():\n    pass\nclass Bar:\n    pass\n")
    out = run("repomap.py", "", str(tmp_path))
    assert "foo" in out and "Bar" in out


def test_tokcount():
    assert run("tokcount.py", "a" * 40).strip() == "10"


def test_skill_files_are_valid():
    root = pathlib.Path(__file__).parent.parent / "skills"
    for d in root.iterdir():
        text = (d / "SKILL.md").read_text()
        assert text.startswith("---\n")
        head = text.split("---\n")[1]
        assert f"name: {d.name}" in head
        desc = [l for l in head.splitlines() if l.startswith("description:")][0]
        assert 0 < len(desc) < 1100
        assert len(text.splitlines()) < 80
