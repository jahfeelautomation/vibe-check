# Contributing

Thanks for looking at Vibe Check. Issues, questions and pull requests are welcome.

## Good ways to help

- Try it on your own launch claim and open an issue where the critique was wrong, vague or missed something.
- Suggest a clearer rule in `rules.md` or a better template in `_templates/`.
- Add a test fixture that shows a gap Vibe Check should catch.

## Before you open a pull request

- Run the checks from the README:
  ```bash
  python -m unittest discover -s tests -v
  ```
- Keep a change focused on one thing, and say in the description what a person will notice.
- Keep `AGENTS.md` short (the tests cap it at 60 lines) and make sure every local link resolves.
- Never commit secrets, real client data or an unsanitized real app. Use made-up data.

## Reporting a security problem

Follow [SECURITY.md](SECURITY.md). Please do not open a public issue for it.

## Code of conduct

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).
