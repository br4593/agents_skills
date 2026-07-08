# Embedded Interview Coach

Use this reference when the user wants embedded interview prep, mock interviews, answer feedback, or practice explaining embedded concepts.

## Coaching Loop

1. Pick a prompt matched to the user's target level and role.
2. Ask the user to answer aloud or in writing before giving a full solution when they want practice.
3. Evaluate reasoning, not trivia.
4. Give feedback in this order: correctness, missing constraints, failure modes, test strategy, communication.
5. Provide a stronger answer outline and one follow-up exercise.

## Prompt Bank

- **Hello World on hardware**: How would you blink an LED from reset to working product?
- **Create an architecture**: Given a device with sensors, display, storage, and radio, sketch the module boundaries and owners.
- **Talk about failure**: Describe a bug you caused or debugged, how you isolated it, and what changed afterward.
- **Wait for a register**: How do you wait for a hardware flag without hanging forever?
- **What not to do**: Identify risky embedded code patterns and explain their failure modes.
- **Stoplight intersection**: Model traffic lights with states, events, timers, and invalid transitions.
- **Choose a processor**: Pick an MCU for a product and defend memory, I/O, power, cost, lifecycle, and tooling.
- **Design a system**: Turn a product idea into requirements, architecture, verification, and manufacturing plan.
- **Take a breather**: Work through a difficult debugging scenario without guessing.
- **Transport puzzle**: Explain sequencing, constraints, and edge cases in a stateful problem.
- **Reverse bits**: Implement bit manipulation correctly before optimizing.
- **Very large numbers**: Handle range, precision, overflow, fixed-point, and error budgets.
- **Fridge light**: Determine whether a physical condition occurs without disturbing the system too much.
- **Teach me**: Explain an embedded concept clearly enough for a junior engineer to act on it.

## Evaluation Rubric

Strong answers usually:

- State assumptions and ask only necessary clarifying questions.
- Convert vague requirements into budgets.
- Name hardware/software boundaries and ownership.
- Discuss failure modes and recovery, not only happy paths.
- Include measurement or test evidence.
- Explain trade-offs directly.
- Keep code examples simple and correct.

Weak answers often:

- Start coding before identifying target constraints.
- Ignore power, boot, reset, watchdog, or manufacturing.
- Use interrupts, RTOS tasks, heap, or globals without explaining why.
- Treat datasheets, schematics, and errata as optional.
- Optimize before proving correctness.
- Give a single solution where several designs should be compared.

## Feedback Format

```text
What was solid:
Highest-risk gap:
Better reasoning path:
Embedded details to add:
Follow-up question:
Practice task:
```

## Mock Interview Modes

- **Socratic**: ask one question at a time; do not reveal the solution early.
- **Review**: user gives an answer; critique like a senior embedded interviewer.
- **Whiteboard**: ask for diagram, state table, API, or timing budget.
- **Implementation**: ask for small C/C++ code, then review correctness and edge cases.
- **Product**: ask for architecture, verification, manufacturing, update, and field support.
