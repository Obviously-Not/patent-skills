package tests

import (
	"os/exec"
	"path/filepath"
	"testing"
)

// Preserve the existing test entrypoint, exercising actual helpers and packages.
func TestSkillPackagesAndHelpers(t *testing.T) {
	root, err := filepath.Abs("..")
	if err != nil {
		t.Fatal(err)
	}
	cmd := exec.Command("python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v")
	cmd.Dir = root
	out, err := cmd.CombinedOutput()
	t.Log(string(out))
	if err != nil {
		t.Fatal(err)
	}
}
