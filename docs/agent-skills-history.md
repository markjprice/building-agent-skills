# A short history of Agent Skills

**Agent Skills** grew from a simple problem: an AI assistant may be able to perform a task, but it does not automatically know your preferred steps, templates, or standards. A **skill** packages that know-how so an AI can use it again when the task comes up.

![Timeline of Agent Skills](The%20Agent%20Skills%20timeline.png)

*Figure 1: Timeline of Agent Skills*

A skill typically contains a file named `SKILL.md`, which describes what the skill does and provides instructions. It can also include examples, templates, reference documents, or scripts. The history of Agent Skills is the story of how this approach grew from a feature in one company's products into a shared format used by many AI tools.

## October 2025: Anthropic introduces skills

On October 16, 2025, Anthropic announced Agent Skills for Claude. Its initial examples included skills for working with Word documents, Excel spreadsheets, PowerPoint presentations, and PDF files. Developers could also create their own skills for tasks that needed specialized instructions.

The idea was to give Claude a way to draw on procedural knowledge when needed. Instead of putting every instruction into every conversation, a user could keep task-specific instructions and supporting files together. The AI could then load the relevant guidance for a matching task.

Source: [Anthropic, Introducing Agent Skills](https://claude.com/resources/articles/skills).

## December 2025: A shared format emerges

On December 18, 2025, Anthropic published Agent Skills as an open standard. This made the format available for other companies and developers to support. A skill created for one compatible tool could potentially be reused with another, rather than being tied to a single provider.

That same day, GitHub announced Agent Skills support for its Copilot coding agent, Copilot CLI, and VS Code Insiders. GitHub said that Copilot could recognize skills already saved for Claude Code. OpenAI's Codex changelog records Agent Skills support on December 19, for its command-line tool and editor extensions.

The distinction between those dates matters: **skills were introduced in October; the open standard followed in December.**

Sources: [Anthropic's announcement](https://claude.com/resources/articles/skills); [GitHub Copilot's announcement](https://github.blog/changelog/2025-12-18-github-copilot-now-supports-agent-skills/); [OpenAI's ChatGPT and Codex changelog](https://learn.chatgpt.com/docs/changelog).

## 2026: Skills spread to more AI tools

In January 2026, Google introduced experimental Agent Skills support in preview builds of Gemini CLI, its developer tool. In the same month, OpenAI deprecated custom prompts in Codex and directed users toward skills for reusable instructions and workflows. These were changes to the developer tools, separate from the later availability of skills in the Gemini and ChatGPT apps.

On March 6, 2026, OpenAI announced a skills beta for ChatGPT Enterprise and Edu. Teams could create reusable workflows that ChatGPT could apply when relevant, with administrators controlling access and sharing. On May 18, Grok announced built-in and custom skills across its website and mobile apps.

These announcements did not all describe the same transition. A company might add a feature called skills, support the shared format, or replace an older customization feature. Each is a separate claim. For example, Grok's May announcement establishes when it launched skills in those apps; it does not, on its own, establish when every aspect of the open standard was supported.

Sources: [Gemini CLI changelog](https://github.com/google-gemini/gemini-cli/blob/main/docs/changelogs/index.md); [OpenAI's Codex changelog](https://learn.chatgpt.com/docs/changelog); [ChatGPT Enterprise and Edu release notes](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes); [Grok's skills announcement](https://x.ai/news/grok-skills).

## September to November 2026: Gemini moves from Gems to skills

On September 30, 2026, Google announced that skills were rolling out in Gemini chat and would replace Gems as a way to tailor Gemini for specific tasks. Gems let people create customized versions of Gemini with their own instructions. Skills offer reusable instructions that can be applied within a conversation, including the ability to combine multiple skills.

Google says its skills use the open, Markdown-based `SKILL.md` standard. Its transition takes place in stages, and dates differ by account type. Google's personal-account guidance says that, starting November 17, 2026, Gems for adults begin transitioning to skills and become read-only. Google lists December 17, 2026, for their removal from Gemini Apps. Its Workspace guidance gives later dates for business, enterprise, and education users, so check Google's current guidance for your account.

Google's transition is a clear example of an older feature being replaced by skills. Other products may continue to offer skills alongside projects, custom instructions, or other ways to tailor an AI.

Sources: [Google's skills announcement](https://blog.google/products-and-platforms/products/gemini/automate-tasks-with-skills/); [Google's Gems transition guide](https://support.google.com/gemini/answer/18560919?hl=en-GB); [Google Workspace transition guidance](https://workspaceupdates.googleblog.com/2026/09/skills-gemini-app-workspace.html).

## October 2026: A neutral home for the standard

On October 22, 2026, Anthropic announced that it was donating Agent Skills to the **Agentic AI Foundation**, a Linux Foundation project. The donation included the Agent Skills name, the GitHub organization, and the agentskills.io domain. Anthropic said that more than 70 agent platforms had integrated the standard.

This gave the format a shared governance home beyond its original creator. It also reflected how far skills had traveled in a year: from an Anthropic feature to a format used across an expanding ecosystem.

Source: [Anthropic, Donating Agent Skills to the Agentic AI Foundation](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation).

## What this means for your skills

The open format gives you a useful starting point for keeping and reusing your expertise. You can inspect a skill's files, maintain a copy, and try it in another compatible tool. You are not limited to the app where you first wrote it.

However, a common format does not mean that every app behaves identically. Apps can differ in how they discover or upload skills, whether they run scripts, which supporting files they accept, and when a skill is activated. Test a skill in each tool where you intend to use it, and review skills from other people before installing them.

For the current specification, visit [agentskills.io](https://agentskills.io/).

*Timeline checked November 26, 2026. Product features, availability, and planned transition dates can change.*

