# Shared blocks

Each file here is one block of text that several skills carry. A skill carries a block between two markers:

    <!-- shared:notice -->
    ...the exact contents of shared/notice.md...
    <!-- /shared:notice -->

Every skill keeps its own copy, so a skill copied on its own still works. `tests/skills_test.go` fails when a skill's copy differs from the file here, or when a skill lacks a block every skill must carry. To change a block, edit the file here and then each copy.
