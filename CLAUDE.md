# my-skills

My personal Claude plugin marketplace. It is used from Claude Code,
Claude on the web and the Claude desktop app.

## Structure
- Marketplace: this repo, listed in `.claude-plugin/marketplace.json`
- Plugin: a group of skills with one purpose, in `plugins/<plugin>/`
- Skill: one task, in `plugins/<plugin>/skills/<skill>/SKILL.md`

## Adding a skill
1. Read the existing plugins and pick the best fit by purpose.
   If none fits, propose a new plugin and ask me first.
2. Check that no existing skill already does this.
3. Create `plugins/<plugin>/skills/<skill>/SKILL.md`.
   The folder name must match `name` in the file.
4. Start SKILL.md with this frontmatter:

   ---
   name: skill-name
   description: What it does. Use when <situations or phrases>.
   ---

5. Write short, numbered instructions below it.
6. Keep its scripts, templates and examples in its own folder.
7. Add it to the skill table in README.md.

A new skill does not need a change in marketplace.json.

## Adding a plugin
1. Create `plugins/<plugin>/.claude-plugin/plugin.json` with
   `name`, `description` and `author`.
2. Add an entry to `.claude-plugin/marketplace.json` with the same
   `name`, a `description`, and `source` set to `./plugins/<plugin>`.
3. Add at least one skill. Do not create empty plugins.

## Updating a skill
1. Read the whole SKILL.md first and change only what was asked.
2. If its purpose changed, update `description` and README.md too.

## Renaming or removing
- Ask me before renaming or removing a plugin; it affects installs.
- Record it in a top-level `renames` object in marketplace.json:
  `"old-name": "new-name"`, or `"old-name": null` if removed.
  Never delete old `renames` entries.
- For a skill, rename the folder and `name` together, then update README.md.

## Backups
- `backup/` holds old copies of skills. Do not read, search, use or change it
  unless I specifically ask for the backup.

## Always
- Use lowercase-with-hyphens for plugin and skill names.
- Do not set `version` anywhere. Updates follow git commits.
- Never commit secrets, API keys or client data.
- Run `claude plugin validate .` before finishing and fix any errors.
- Work on a branch and open a pull request. Do not push to main.
