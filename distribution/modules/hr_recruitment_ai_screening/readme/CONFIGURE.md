System parameters (*Settings, Technical, System Parameters*), all prefixed with
`hr_recruitment_ai_screening.`:

| Parameter | Meaning |
|---|---|
| `ai_enabled` | Master switch, exactly `1`. Remove it to stop every call at once. |
| `ai_screening_enabled` | `1` to queue and assess résumés. |
| `api_key` | Key of the service. |
| `endpoint` | Chat completion address, OpenAI-compatible. Default: OpenRouter. |
| `model` | Default: `openrouter/free`. |
| `evaluation_instructions` | Instructions given to the model, in your own words and language. |

The addresses of your database, never sent, are recognised by
`mail_gateway_no_echo`.
