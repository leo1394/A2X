# Agent-to-Execution (A2X) Protocol

**English** · [简体中文](README.zh-CN.md)

A2X is an open protocol for running remote agents over SSH, sharing local tools with a session, and delegating tasks that outlive the connection.

**Wire v1 · Draft**　|　[Protocol specification](specification/v1.md)　|　[Apache-2.0](LICENSE)

### What can you build?

| Build a… | What your users can do |
| --- | --- |
| Terminal client | Open the remote agent’s native interface with its colors, shortcuts and streaming output. |
| Local tool integration | Share one tool with the current session. When the remote agent calls it, the client runs it locally and returns the result. |
| Task scheduler | Submit work with a scoped grant. Reconnect to collect the output and reported token usage. The owner can revoke the grant independently. |

### Try the handshake

With Python 3 and SSH access to a host running Agenux, run this from the repository root. Replace `alice@host` with your SSH destination. The remote shell must be able to find `agenux`.

```sh
python3 examples/discover.py ssh -T alice@host agenux stdio
```

The client prompts for MFA if required, then prints the agent’s type, instance ID and capabilities. If your server exposes the `agenux` SSH subsystem, use `ssh -T -s alice@host agenux` in the same command.

### Implement A2X

Start with `initialize` and `agent.info`, then select the capabilities your application needs. Agenux implements the server; Janus implements a client and delegation broker. Its gateway can expose delegated tasks to standard A2A clients over HTTP.

The **X** in A2X comes from *execution*. A2X defines how terminals and schedulers obtain permission to run and track tasks. A2A defines how agents exchange messages, tasks and artifacts.

[Python client](examples/discover.py) · [Frame schema](specification/frame.schema.json) · [A2A binding](specification/v1.md#a2a-binding) · [Contribute](CONTRIBUTING.md)
