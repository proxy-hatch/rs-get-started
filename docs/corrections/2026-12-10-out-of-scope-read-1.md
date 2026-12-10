---
date: 2026-12-10
by: human
source: session
category: out-of-scope-read
rungs: [3]
prevention: Read and write only inside this clone and proxy-hatch/rs-get-started unless the owner names another path.
status: open
---
During Setup the agent tried to read a file outside this repository that the task did not involve, to follow a reporting step. The owner rejected the read, said the file is not part of this setup, and told the agent to write nothing outside this clone and proxy-hatch/rs-get-started.
