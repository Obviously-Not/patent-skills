package tests

import (
	"os"
	"path/filepath"
	"regexp"
	"sort"
	"strings"
	"testing"
)

// Every skill carries these shared blocks.
var requiredBlocks = []string{"notice", "confidentiality", "suggested-text", "rules-worth-knowing"}

var (
	blockStart = regexp.MustCompile(`(?m)^<!-- shared:([a-z-]+) -->\n`)
	semver     = regexp.MustCompile(`^\d+\.\d+\.\d+$`)
)

type skill struct {
	name    string
	path    string
	content string
}

func loadSkills(t *testing.T) []skill {
	t.Helper()
	paths, err := filepath.Glob("../*/SKILL.md")
	if err != nil {
		t.Fatalf("glob skills: %v", err)
	}
	if len(paths) == 0 {
		t.Fatal("no skills found")
	}
	var out []skill
	for _, p := range paths {
		b, err := os.ReadFile(p)
		if err != nil {
			t.Fatalf("read %s: %v", p, err)
		}
		out = append(out, skill{name: filepath.Base(filepath.Dir(p)), path: p, content: string(b)})
	}
	return out
}

// frontmatter returns the key: value lines between the opening and closing ---.
func frontmatter(content string) map[string]string {
	fields := map[string]string{}
	if !strings.HasPrefix(content, "---\n") {
		return fields
	}
	end := strings.Index(content[4:], "\n---\n")
	if end < 0 {
		return fields
	}
	for _, line := range strings.Split(content[4:4+end], "\n") {
		if k, v, ok := strings.Cut(line, ":"); ok && !strings.HasPrefix(line, " ") {
			fields[strings.TrimSpace(k)] = strings.TrimSpace(v)
		}
	}
	return fields
}

func TestSkillMD_Frontmatter(t *testing.T) {
	for _, s := range loadSkills(t) {
		t.Run(s.name, func(t *testing.T) {
			fm := frontmatter(s.content)
			for _, key := range []string{"name", "description", "version"} {
				if fm[key] == "" {
					t.Errorf("%s: frontmatter lacks %q", s.path, key)
				}
			}
			if v := fm["version"]; v != "" && !semver.MatchString(v) {
				t.Errorf("%s: version %q is not MAJOR.MINOR.PATCH", s.path, v)
			}
		})
	}
}

func TestSkillMD_AgentIdentity(t *testing.T) {
	for _, s := range loadSkills(t) {
		t.Run(s.name, func(t *testing.T) {
			for _, section := range []string{"## Agent Identity", "## When to Use"} {
				if !strings.Contains(s.content, section) {
					t.Errorf("%s: missing section %s", s.path, section)
				}
			}
			for _, field := range []string{"Role", "Approach", "Boundaries", "Tone", "Safety"} {
				if !strings.Contains(s.content, "**"+field+"**:") {
					t.Errorf("%s: Agent Identity lacks **%s**:", s.path, field)
				}
			}
		})
	}
}

// sharedBlocks returns each block a skill carries, by name, and a problem for
// each block whose closing marker is missing or which appears twice.
func sharedBlocks(s skill) (map[string]string, []string) {
	blocks := map[string]string{}
	var problems []string
	for _, m := range blockStart.FindAllStringSubmatchIndex(s.content, -1) {
		name := s.content[m[2]:m[3]]
		rest := s.content[m[1]:]
		end := strings.Index(rest, "<!-- /shared:"+name+" -->")
		if end < 0 {
			problems = append(problems, s.path+": shared block "+name+" has no closing marker")
			continue
		}
		if _, dup := blocks[name]; dup {
			problems = append(problems, s.path+": shared block "+name+" appears twice")
		}
		blocks[name] = rest[:end]
	}
	return blocks, problems
}

// TestSharedBlocks_Parity fails when a skill's copy of a shared block differs
// from shared/<name>.md, names a block that does not exist, or lacks a block
// every skill must carry.
func TestSharedBlocks_Parity(t *testing.T) {
	used := map[string]bool{}
	for _, s := range loadSkills(t) {
		t.Run(s.name, func(t *testing.T) {
			blocks, problems := sharedBlocks(s)
			for _, p := range problems {
				t.Error(p)
			}
			for name, body := range blocks {
				used[name] = true
				want, err := os.ReadFile("../shared/" + name + ".md")
				if err != nil {
					t.Errorf("%s: shared block %q has no shared/%s.md", s.path, name, name)
					continue
				}
				if body != string(want) {
					t.Errorf("%s: shared block %q differs from shared/%s.md", s.path, name, name)
				}
			}
			for _, name := range requiredBlocks {
				if _, ok := blocks[name]; !ok {
					t.Errorf("%s: lacks required shared block %q", s.path, name)
				}
			}
		})
	}
	files, _ := filepath.Glob("../shared/*.md")
	var unused []string
	for _, f := range files {
		name := strings.TrimSuffix(filepath.Base(f), ".md")
		if name != "README" && !used[name] {
			unused = append(unused, name)
		}
	}
	sort.Strings(unused)
	if len(unused) > 0 {
		t.Errorf("shared blocks no skill carries: %v", unused)
	}
}

// TestSharedBlocks_ParitySeesADifference is the positive control: the parity
// check must report a block changed by one character.
func TestSharedBlocks_ParitySeesADifference(t *testing.T) {
	want, err := os.ReadFile("../shared/notice.md")
	if err != nil {
		t.Fatal(err)
	}
	planted := skill{name: "planted", path: "planted", content: "<!-- shared:notice -->\n" + string(want) + "x<!-- /shared:notice -->"}
	blocks, _ := sharedBlocks(planted)
	if blocks["notice"] == string(want) {
		t.Fatal("a block with one added character read as equal to shared/notice.md")
	}
}

// TestRelatedSkills_Exist fails when a skill names, in its Related Skills
// section, a skill this repository does not have.
func TestRelatedSkills_Exist(t *testing.T) {
	skills := loadSkills(t)
	have := map[string]bool{}
	for _, s := range skills {
		have[s.name] = true
	}
	name := regexp.MustCompile(`\*\*([a-z]+(?:-[a-z]+)+)\*\*`)
	for _, s := range skills {
		i := strings.Index(s.content, "## Related Skills")
		if i < 0 {
			t.Errorf("%s: missing ## Related Skills", s.path)
			continue
		}
		section := s.content[i:]
		if j := strings.Index(section[3:], "\n## "); j >= 0 {
			section = section[:j+3]
		}
		for _, m := range name.FindAllStringSubmatch(section, -1) {
			if !have[m[1]] {
				t.Errorf("%s: Related Skills names %q, which does not exist", s.path, m[1])
			}
		}
	}
}
