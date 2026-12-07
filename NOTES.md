The feed chose the last number in experience ranges, missed mixed-case city aliases, and treated case variants as separate listings.
Changed range parsing to use the first number and made city normalization and deduplication case-insensitive.
Added search filters for normalized city, title text, and fresher eligibility, with newest-first sorting.
Added a standard-library GET /jobs endpoint, documented its local run command, and retained the existing lightweight setup.
Added a responsive static frontend with a city filter, role search, fresher feed, and newest-first job cards.
Renamed the demo for fictional Pehla Kadam and labeled all listings as made-up; prompt excerpts are in AI_PROMPTS.md.
No files or features were discarded.
Deployment is pending: no host CLI, Git remote, or deployment credentials are configured in this workspace.
