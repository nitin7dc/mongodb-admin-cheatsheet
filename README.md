# MongoDB cluster admin cheat sheet

A single-page reference for the people who keep MongoDB replica sets and sharded clusters running. Every command is marked by how risky it is to run, so you can tell at a glance what is safe to type into a production shell.

Pure HTML and CSS. No JavaScript, no build step, no network requests.

**Open it: https://nitin7dc.github.io/mongodb-admin-cheatsheet/**

![The top of the cheat sheet: the title, the three risk levels, and a diagram of where to run commands in a sharded cluster](docs/preview.png)

## What it covers

Written for `mongosh` on self-managed MongoDB 6.0 to 8.0.

| Section | What is in it |
| --- | --- |
| Start and stop | Starting and stopping the service, logs, process IDs, safe and unsafe kills, recovering after an unclean shutdown |
| Connect | Connection strings for replica sets, routers, single members, TLS and scripts |
| First look | Six read-only commands for a health check, with what a good answer looks like |
| Replica sets | Status, member states, adding and removing members, reconfiguration, failover, rolling maintenance, resync, read and write concerns |
| Sharded clusters | Status, shard keys, resharding, the balancer, chunks, zones, removing a shard |
| Users and roles | Creating users and roles, the built-in roles worth knowing, key files |
| Monitoring | Running operations, server health, the profiler, slow query logs |
| Indexes | Building, hiding, dropping and measuring indexes |
| Backup and restore | `mongodump`, `mongorestore`, snapshots, and what changes for sharded clusters |
| Maintenance and upgrades | Major version upgrades, compaction, validation, runtime parameters |
| Configuration file | Starting points for `mongod.conf` and `mongos.conf` |
| Host checklist | The operating system settings MongoDB depends on, and how to check each one |
| Troubleshooting | Symptom, what to check first, and the usual cause |

## How commands are marked

| Mark | Meaning |
| --- | --- |
| No mark | Reads only. Safe to run on a live cluster. |
| **Changes** | Alters configuration or data. Fine when you mean it. |
| **Disruptive** | Can trigger an election, block writes, or destroy data. Read it twice. |

Lines that start with `$` run in your system shell. Everything else is typed into `mongosh`.

## Use it

Use the [live page](https://nitin7dc.github.io/mongodb-admin-cheatsheet/), or keep your own copy: clone the repository and open `index.html` in a browser. That is all it needs.

```sh
git clone https://github.com/nitin7dc/mongodb-admin-cheatsheet.git
cd mongodb-admin-cheatsheet
open index.html        # macOS. Use xdg-open on Linux, or start on Windows.
```

- **Search:** everything is on one page, so your browser's find covers all of it.
- **Navigation:** the sidebar lists every section and sub-section, and marks where you are as you scroll in browsers that support CSS scroll markers.
- **Dark mode:** follows your system setting. The Theme control in the sidebar overrides it. With no JavaScript there is nowhere to store the choice, so it resets when you reload the page.
- **Wide screens:** from 1600 pixels across, commands are laid out two abreast to cut down on scrolling.
- **Print or save as PDF:** use your browser's print dialog. The print layout drops the navigation, switches to two columns and comes to about 10 pages.
- **Phones and keyboards:** every section ends with a link back to the contents on small screens, and a "Skip to content" link appears when you press Tab.
- **Offline:** the fonts are in the repository, so it works on a machine with no internet access.

### Publish it with GitHub Pages

In the repository on GitHub, go to Settings, then Pages. Under "Build and deployment", choose "Deploy from a branch", pick `main` and the `/ (root)` folder, and save. The page is served from `index.html` with no further setup.

## Project layout

```
index.html                    All the content
assets/style.css              All the styling, including dark mode and print
assets/fonts/                 IBM Plex Sans, Sans Condensed and Mono (SIL Open Font License)
assets/favicon.svg            The tab icon, with PNG copies for browsers that need them
tools/format.py               Helper for contributors: sets layout classes and syntax colours
tools/check.py                Checks the page is sound; also run on every pull request
.github/workflows/check.yml   Runs tools/check.py on GitHub
docs/preview.png              The screenshot in this README
docs/social.png               The image shown when a link to the page is shared
```

## How the commands were tested

In December 2026 the commands were run as written against throwaway clusters in Docker:

- **MongoDB 8.0:** a five-member replica set, and a sharded cluster with three config servers, three shards and two routers with key-file authentication. This covered the replica set, sharding, users, monitoring, index, backup and maintenance commands, the sample configuration files (with TLS), and the kill and recovery steps.
- **MongoDB 6.0 and 7.0:** the commands whose behaviour depends on the version, on a single-member replica set and a minimal sharded cluster.

Not run, because the test containers could not: the `systemctl` and `journalctl` lines, the `mongodb+srv://` connection string, and `timedatectl`, `numactl` and `blockdev` from the host checklist. Recommended values in the host checklist that MongoDB does not report itself (limits, readahead, keepalive) come from MongoDB's production notes.

## Contributing

Corrections and additions are welcome. A wrong command in a cheat sheet is worse than a missing one, so accuracy comes first. See [CONTRIBUTING.md](CONTRIBUTING.md) for the format of an entry and what a good one looks like.

## A word of caution

This is a memory aid, not a runbook. Commands behave differently across versions and topologies. Check anything unfamiliar against the [official MongoDB manual](https://www.mongodb.com/docs/manual/) for your version, and try it somewhere that is not production first.

## Licence

The content and code are released under the [MIT Licence](LICENSE). The bundled IBM Plex fonts are licensed under the [SIL Open Font License 1.1](assets/fonts/OFL.txt).

This is an unofficial, community project. MongoDB is a registered trademark of MongoDB, Inc., which has no connection with it.
