# TODO

## Plan approval
- [x] Gather repo context (main loop, router, AI brain, wake-word, memory)

## Implementation steps
- [x] Update `assistant/brain.py`:
  - [x] Add a system prompt for consistent assistant behavior
  - [x] Add conversation memory + short rolling history
  - [x] Ensure memory file exists/handles first run
- [x] Update `voice/wakeword.py`:
  - [x] Change wake word from `jarvis` to `hey nova`
- [x] Update `main.py`:
  - [x] Gate listening behind wake word (“Hey NOVA”)
  - [x] On wake: listen for command, route intents, call `ask_ai()` with context
- [x] Basic testing:
  - [ ] Confirm keyword intents still trigger
  - [ ] Confirm AI responses are more consistent
  - [ ] Confirm memory persists across turns

