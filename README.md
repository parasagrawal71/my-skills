# my-skills

My personal Claude skills, grouped into plugins that can be installed
separately.

## Skills

| Plugin | Skill | What it does |
|---|---|---|
| core | list-skills | Lists available skills by plugin and what they do |
| learning | video-notes | Turns a YouTube video, Short, Instagram reel, video file or transcript into short revision notes, added to the project's "Video notes" artifact after you approve a preview |

## Structure

```
my-skills/
├── .claude-plugin/marketplace.json    catalog of plugins
├── plugins/
│   └── core/                          one plugin = one purpose
│       ├── .claude-plugin/plugin.json
│       └── skills/
│           └── list-skills/SKILL.md   one folder = one skill
├── CLAUDE.md                          rules Claude Code follows here
└── README.md
```

## Install

Adding the marketplace installs nothing by itself. You then choose plugins.
Install each plugin through option 1 or option 2, not both.

### 1. Claude web or desktop app
1. Open Customize > Plugins.
2. Choose Add > Add marketplace and enter `parasagrawal71/my-skills`.
3. Add the plugin you want, such as `core`.

It is saved to your account, so it also reaches Claude Code when you sign in
with the same account. For a private repo, connect GitHub when asked and give
the Claude GitHub App access.

### 2. Claude Code only
```
/plugin marketplace add parasagrawal71/my-skills
/plugin install core@my-skills
/reload-plugins
```
This stays on that computer and is not added to your Claude account.

### 3. One plugin, without the marketplace
```
cd plugins && zip -r core.zip core
```
Upload it from Customize > Plugins > Add > Upload plugin.

### 4. One skill only
- Claude Code: copy the skill folder into `~/.claude/skills/`.
- Web or desktop: zip the skill folder and upload it the same way.

Options 3 and 4 are copies. They do not update when this repo changes.

## Use

Type `/core:list-skills`, or ask "What skills do I have?"
To filter, use `/core:list-skills core`.

## Add a skill

### With Claude (recommended)
1. Open this repo in Claude Code, either at claude.ai/code or locally.
   Do not use a normal chat: it does not load CLAUDE.md.
2. Say: "Add a skill to core that does X."
3. Review the pull request and merge it.

### By hand
1. Create `plugins/<plugin>/skills/<skill>/SKILL.md`. Copy `list-skills`
   as a starting point.
2. Make the folder name match `name` in the file.
3. Add it to the table above, then commit and push.

## Add a plugin
1. Create `plugins/<plugin>/.claude-plugin/plugin.json`.
2. Add a matching entry to `.claude-plugin/marketplace.json`.
3. Add its first skill.

## Change a skill
Edit its SKILL.md, then commit and push. If its purpose changed, update its
`description` and the table above.

## Get the latest changes
- Web or desktop: open Customize > Plugins and select Check for updates,
  or turn on Sync automatically for this marketplace.
- Claude Code: run `/plugin marketplace update my-skills`, then
  `/reload-plugins`. For automatic updates, run `/plugin`, open
  Marketplaces, select my-skills and turn on auto-update.

## Test before pushing
```
claude plugin validate .
claude --plugin-dir ./plugins/core
```

## Maintain
- Keep one purpose per plugin and one task per skill.
- Merge skills that overlap and remove ones you no longer use.
- Do not set `version`. If it is set, changes do not arrive until you raise it.
- Avoid renaming plugins. If you must, add a `renames` entry in
  marketplace.json (see CLAUDE.md).
- Never commit secrets or client data.

## Remove
- Web or desktop: open the plugin's menu and choose Remove.
- Claude Code: `/plugin uninstall core@my-skills`

## Troubleshooting

| Problem | Try |
|---|---|
| Skill is missing | Check the plugin is on, update it, then start a new session |
| Skill does not start by itself | Make `description` say when to use it, or type its name |
| Change does not appear | Check it is merged to main, then update |
| Upload fails | Check the folder name matches `name` |
| Skills do not run on web | Turn on code execution in Settings > Capabilities |
