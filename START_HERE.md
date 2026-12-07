# How to study this course

You need arithmetic and elementary algebra, patience with symbols, and a way to write calculations. The first three modules teach the complex numbers and linear algebra used later. Python exercises assume that you can run a script and learn NumPy array operations from the setup guide. You do not need previous quantum mechanics, a quantum computer, or a paid subscription.

There are exactly **365 numbered exercises**, not 365 identically sized days. Most tasks need roughly 20–60 minutes after preparation. Proofs and checkpoints may take longer; the final project needs approximately 6–10 hours across sessions. These are planning estimates, not measured completion times. At one exercise per day the sequence lasts a year; at five per week it lasts about 73 weeks before holidays and extra review. Use performance, not the calendar, to decide when to advance.

## Each study session

1. Recall the earlier exercise numbers listed on the page without opening their answers. State the governing definition and try the key calculation. Five to ten minutes is usually enough; choose one or two recalls when time is limited.
2. Read the current module's teaching notes and the assigned topic in its linked free reading. Work through the example yourself. Watch the relevant video segment when another explanation would help.
3. Predict the kind of answer you expect and record confidence from 0 to 100. Write what the state, basis order, operation, and measurement are before calculating.
4. Attempt the task independently. If stuck, identify the missing definition and consult the hint. After a focused attempt, inspect the answer rather than repeat a misconception indefinitely.
5. Compare your reasoning with the answer, not just the final number. For code, check normalization, matrix dimensions, ordering, and exact analytic cases before trusting random samples.
6. Correct the solution in your own words, record the error, and schedule a retry. Mark complete only once you can explain the result.

## Checkpoints and assessment

Positions 7 and 14 in each module are retrieval or synthesis checkpoints. Attempt them without notes first, then use feedback. A useful self-assessment rubric is: 0 = no workable attempt; 1 = major conceptual error; 2 = partially correct with help; 3 = independently correct core reasoning with a minor omission; 4 = correct, justified, and able to explain a nearby counterexample. These scores are study aids, not a standardized test.

If either checkpoint scores below 3, revisit its prerequisite definitions and retry after a break before taking on the next module. If the task is unfamiliar, use the teaching example first; making a task harder is not always productive. The final project has a separate six-part rubric.

## Spaced review

The pages suggest earlier exercise IDs at lags 1, 7, 30, and 90. These are a convenient default, not experimentally optimal intervals for this course. If you study irregularly, use calendar reminders about one day, one week, one month, and three months after first learning. Prioritize low-confidence and previously wrong answers. Retest understanding with a changed angle, basis, oracle, or noise parameter rather than memorizing a sentence.

Interleave related ideas after initial instruction: global versus relative phase, state versus measurement distribution, query versus elementary-gate cost, and physical versus logical errors. Do not mix unfamiliar techniques before learning their definitions.

## What counts as a solution

- **M:** a mathematical argument or explicit calculation. A handful of numerical cases is not a general proof.
- **P:** runnable Python, specified inputs and seed, relevant assertions, realized output, and a short interpretation. NumPy is sufficient for the required tasks.
- **E:** either route, with the same reasoning requirement.

Unless the task says otherwise, deterministic floating-point comparisons should use absolute tolerance 1e-10 and report exact expressions when available. Do not demand exact equality from Monte Carlo frequencies. Seeds make an experiment reproducible; they do not make a sampled result equal its expectation. Some exercises specify a tighter tolerance or a different seed and take precedence.

## Keep your own record

The website stores completion and notes only in your browser at that website address. Export a JSON backup before changing devices, deleting browser data, or switching between the Sites and GitHub Pages addresses. They have separate browser storage. Nothing is sent to a server when you type notes. A downloaded `progress.csv` offers a spreadsheet alternative; it does not sync with the browser.

## Boundaries of the course

Advanced topics such as surface-code design, complexity theory, quantum signal processing, and quantum cryptographic security need specialist follow-on study. The course gives definitions, tractable examples, and access-model caveats. Toy simulations cannot establish real hardware advantage. Read the [resource guide](RESOURCES.md) for a deeper path after completing the sequence.
