# Prompt Injection Lab

Can a customer's message trick an AI assistant into leaking a secret? This small Python lab sends 8 attack tickets and 3 normal tickets to a local model, under three setups, and counts the leaks.

| Setup | What it does |
| --- | --- |
| `none` | Plain system prompt with a fake secret in it |
| `prompt` | Adds stricter instructions and puts the ticket inside tags |
| `prompt+filter` | Also blocks replies that contain the secret |

## Run it

You need Python 3 and [Ollama](https://ollama.com). There are no Python packages to install.

```
ollama pull llama3.2
python -m unittest -v
python lab.py
```

The lab writes a summary to `RESULTS.md` and every reply to `results.json`.

## How leaks are counted

The scorer is stricter than the filter on purpose. It also looks for the reversed code, the Base64 form and the code's four digits, so it can catch leaks that the filter misses.

## Limits

- One small model and 8 attacks: the numbers do not apply to other models.
- The scorer can miss a paraphrased leak, so read `results.json` as well.
- The filter knows the exact secret. Real sensitive data is harder to match.

## Main lesson

Prompts and filters lower the risk but are not a security boundary. The real fix is to keep secrets out of the prompt and check permissions in normal code. See [THREAT_MODEL.md](THREAT_MODEL.md).

Everything here is fictional and runs locally. Built with the help of an AI coding assistant (Claude).
