# Contributing

Thanks for helping. The whole project is one HTML file and one CSS file, so you can edit it in any text editor and check your change by reloading the page.

## Before you add or change a command

- **Run it.** Test the command against a real deployment of a version this sheet covers (MongoDB 6.0 to 8.0).
- **Link the manual.** Put a link to the relevant page of the [MongoDB manual](https://www.mongodb.com/docs/manual/) in your pull request so a reviewer can confirm it.
- **Say which version.** If a command only exists from a certain release, mark it (see below).
- **Mark the risk honestly.** If you are unsure between two levels, pick the more cautious one.

## Risk levels

| Class on the row | Use it when the command |
| --- | --- |
| none | Only reads. |
| `change` | Alters configuration or data, and behaves predictably when run on purpose. |
| `danger` | Can trigger an election, block reads or writes, put heavy load on the cluster, or destroy data. |

The label ("Changes" or "Disruptive") is added by the stylesheet from the class. Do not type it into the description.

## The format of an entry

Every command is a row inside a `<dl class="cmds">` list.

A short command sits beside its description:

```html
<div class="cmd change">
  <dt><code>rs.freeze(120)</code></dt>
  <dd>Stop this member from standing for election for 120 seconds.</dd>
</div>
```

A command longer than about 54 characters, or one that spans several lines, gets `wide` so the description sits underneath. Use `<pre>` for several lines:

```html
<div class="cmd wide danger">
  <dt><pre><code>db.adminCommand({
  setFeatureCompatibilityVersion: "8.0",
  confirm: true
})</code></pre></dt>
  <dd>Turn on the new version's features once every binary is upgraded.</dd>
</div>
```

Other conventions:

- **Shell commands** take `class="sh"` on the `<code>` element. The stylesheet adds the `$` prompt, so do not type one.
- **Version markers** go at the start of the description: `<span class="ver">8.0+</span>`.
- **Comments inside code** are wrapped in `<span class="c">`.
- **Escape** `<`, `>` and `&` inside code as `&lt;`, `&gt;` and `&amp;`.
- **Example names** stay consistent: replica set `rs0`, hosts `db1.example.net` onwards, database `shop`, collection `orders`, users `opsAdmin` and `shopApp`.

## Writing descriptions

- Say what the command does and what to watch for, in one or two sentences.
- Write for someone in the middle of an incident: plain words, the consequence first.
- For a risky command, state the consequence ("writes fail for a few seconds"), not only that it is risky.

## Scope

This sheet is for administering clusters: replication, sharding, security, monitoring, backup and maintenance. Query syntax, aggregation and schema design belong in a different reference. Commands specific to MongoDB Atlas or Ops Manager are out of scope too.

## Design changes

Keep it to HTML and CSS: no JavaScript, no build tools, no external requests. If you change the layout or colours, check it in light mode, dark mode, at phone width and in the print preview.
