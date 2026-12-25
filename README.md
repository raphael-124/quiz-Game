# Quiz Game

A lightweight command-line True/False quiz game written in Python. Each round picks 10 random questions from the question bank, checks your answers and keeps your score.

## Features

- Random selection of 10 questions per round from a bank of ~50 True/False questions
- Flexible answer input: `true`/`false`, `t`/`f`, `yes`/`no`, `1`/`0`
- Live score after every question and a final score at the end
- No dependencies — pure Python standard library
- Simple command-line interface, no account required

## Quick Start

1. Make sure you have Python 3.8+ installed.
2. From the project root, run:

```bash
python main.py
```

### Accepted answers
`true`/`false`, `t`/`f`, `yes`/`no`, `y`/`n`, or `1`/`0` (case-insensitive).

### How to run tests
No test suite yet — run the game directly with `python main.py`.

### Sample gameplay
```text
Q040: Humans can breathe and swallow at the same time. (True/False)
Your answer: true
❌ That's wrong.
The correct answer was: False.
Your current score is: 0/1.

Q045: Your heart is located on the right side of your chest. (True/False)
Your answer: false
✅ You got it right!
The correct answer was: False.
Your current score is: 1/2.

...

🎉 You've completed the quiz!
Your final score is: 6/10.
```

## Files

- `main.py` — quiz flow, answer checking and score tracking
- `data.py` — the question bank
- `question_model.py` — the `Question` model and random question selector

## Adding Questions

Add a new entry to `quiz_data` in `data.py`:

```python
{"question": "Your question here.", "answer": "True"},
```

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to get started. Feel free to open an issue for bugs, ideas, or questions.

## Support

If you find this project useful, consider giving it a ⭐ on GitHub — it helps others discover it.
