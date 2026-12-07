# Validation and limits

The course contains365 numbered exercises:26 modules of14 plus one capstone. Every exercise has a task, a mode, a hint, and a worked answer or assessment rubric. The source bank and generated pages are checked for matching content, unique titles and numbers, required fields, module sizes, and local links.

## Executable checks

- `scripts/check_course.py`: structural integrity and Markdown links, including answer anchors and resource-video codes through generated resources.
- `content/foundations_checks.py`, `content/algorithms_checks.py`, and `content/advanced_checks.py`: independent numerical calculations against explicit answer targets, including the Python exercises covered by each audit. The scripts report their scope; numerical checks do not prove general mathematical statements.
- `tests/test_quantum_tools.py`: basis ordering, tensor lifting, partial traces, local noise convention, Grover's analytic probabilities, physical density matrices, and Wilson interval endpoints.
- `solutions/capstone_reference.py`: all16 ideal/noisy search configurations, normalization/Hermiticity/positivity, analytic ideal probabilities, and reproducible shot results.
- `scripts/check_website.py`: local links, assets, anchor targets, unique page IDs, and all365 exercise/hint/answer sections.

The GitHub workflow runs these checks before deployment. Failed checks stop publication. The build identifier is available at `build-info.json` on either website address.

## What these checks cannot certify

They do not establish that every proof is complete, every open-ended answer is the only acceptable answer, every resource remains available, or every learner will interpret each sentence identically. Structural checks are not a substitute for subject-matter review. Simulated noise is a specified model, not measured hardware behavior. Small dense-matrix experiments do not establish computational advantage.

Linked sources were located or checked on2026-12-07. YouTube metadata and official course indexes support the links; full playback, accessibility of every caption track, and regional availability were not tested. No paid book was purchased or reproduced.

The course is designed for broad understanding. Specialist topics in later modules are introductions with explicit assumptions and small examples. Completing this sequence is a starting point for reading research, not a credential of exhaustive mastery.

## Release verification

The release audit executed every required Python exercise's numerical reference checks:27 foundation exercises,19 algorithm exercises,16 advanced exercises, and the final capstone. The foundations script additionally checks76 other numerical exercises (103 numbered exercises total). The other audit scripts also test selected mathematical targets; they do not claim exhaustive proof coverage. Six simulator tests and three hosting-adapter tests passed.

The built site has38 HTML pages. Its checker passed3,702 local link/asset checks and verified all365 exercise/hint/answer sections. Headless Chrome checks passed at desktop1440px and mobile390px: filters, search, exercise navigation, answer disclosure, completion and note persistence, JSON backup export/import, malformed and cross-course backup rejection, deep links, reading without JavaScript, and direct-file search. The qubit explorer correctly changes X-basis probabilities with phase while leaving Z probabilities fixed for equatorial states. Desktop and mobile screenshots were inspected; no browser JavaScript errors were observed.

The local-noise implementation was additionally compared with an independent sum over all64 joint three-qubit Pauli branches on an asymmetric complex state. This checks the noise composition directly, beyond checking only matrix invariants or the noiseless limit.
