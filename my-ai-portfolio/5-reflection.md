# 5. Reflection

> DRAFT written from what actually happened in this project. Rewrite it in your own words, add your own examples, then delete this line.

## What AI did well
- It produced a complete working first version quickly: the app, the formula, 33 unit tests, the prompts and the README.
- Once the numbers were forced into the prompt, the model wrote supportive messages that contained the exact values (20/20 in my re-test).
- It explained errors and gave exact commands when I got stuck.

## Where it failed
- The AI-written code used a model name that Groq had already retired, so the first real run failed with a 404 error.
- With my first prompt (v1), 4 of 20 messages left out the exact "classes needed" number. An AI message cannot be trusted just because it sounds right; the number has to be checked.
- Some instructions were too long and I needed them in smaller steps.

## What I learned
- Let code do the calculations and let the AI only write the words, then check the AI's output with code.
- Test with several inputs, change one thing at a time, and report the result honestly, even from a small test.
- A secret key stays in `.env` or Streamlit Secrets and never goes to GitHub.
- How to run a Streamlit app, read an API error, and publish work on GitHub in clear commits.

## What I will do differently
- Check model names, versions and limits in the provider's current documentation before running AI-written code.
- Write the tests and the output checks first, and commit to GitHub in small steps from the start.
- Repeat evaluations several times, with more inputs, before claiming that an improvement is real.
