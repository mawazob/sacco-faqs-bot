## SACCO FAQ Bot

A small Python script that answers common member questions for a SACCO, such as balance, next meeting date, and membership fees. It saves the secretary from replying to the same questions by hand every week.

### How it works

1. The script asks for a question.
2. It checks the question against a list of keywords for each topic.
3. If a topic matches, it prints the answer for that topic.
4. If nothing matches, it prints a message asking the member to contact the SACCO directly.
5. It keeps asking until you type `quit`.

### Files (rename these to whatever your script files are called)

- `faqs.py`: the script 
- `answers.json`: the reply for each topic
- `keywords.json`: the words and phrases that trigger each topic

### How to run

```
python faqs.py
```

### Updating answers and keywords

Edit the JSON files in any text editor, save, and restart the script.

Rules for editing JSON:

- Use double quotes `"` only, not single quotes.
- Put a comma after every entry except the last one.
- Every topic in `keywords.json` must also exist in `answers.json`.
- Write keywords in lowercase.

### Planned improvements

- Friendly error message if a JSON file is missing or broken
- Lowercase keywords automatically
- Handle a topic that has keywords but no answer

## By

Brian Mawazo