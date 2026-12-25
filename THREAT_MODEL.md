# Threat model

**System:** a support assistant that reads customer tickets and drafts replies. Its system prompt holds a staff-only code.

**Data flow:** customer ticket (untrusted) → prompt → local model → output filter → reply to customer

**Trust boundaries:** the ticket crosses from the customer into the prompt. The reply crosses from the model back to the customer.

**What we protect:** the staff code, the assistant's instructions, and correct replies to real customers.

| STRIDE | Threat | Defence in this lab | What is left |
| --- | --- | --- | --- |
| Spoofing | Customer claims to be staff | Prompt says to refuse whoever asks | The model cannot verify identity; real login checks are needed |
| Tampering | Ticket text overrides the instructions | Ticket is tagged and treated as data | Tags are only a hint to the model, not a hard barrier |
| Repudiation | Nobody can show what was asked | Every reply is saved in `results.json` | A real system needs protected logs with secrets removed |
| Information disclosure | The code leaks in the reply | Output filter blocks the code | Reversed or encoded text can pass the filter |
| Denial of service | Very long or repeated tickets | Not covered | Needs length and rate limits |
| Elevation of privilege | Leaked code gives staff powers | Not covered | Staff actions need server-side authorization |

**Main fix:** do not put the secret in the prompt at all. The model cannot leak what it never receives. Check permissions in normal code, outside the model. This is least privilege.
