# agent-factory-target

Lab target for an agent software factory (see [jokarl/labs](https://github.com/jokarl/labs), folder `agent-factory`). Opening an issue here starts the factory: agents propose a design on the issue, and after a maintainer replies `/approve`, they open a draft pull request, review it and attack its preview deployment. Only a code owner can approve and merge.

The service in `app/` is **deliberately vulnerable** (reflected input on `/search`, stack traces from debug mode). Do not deploy it anywhere else.

Commands on an issue, from the owner or a collaborator: `/approve`, `/revise <what to change>`, `/stop`.
