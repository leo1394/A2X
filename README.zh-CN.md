# Agent-to-Execution（A2X）协议

[English](README.md) · **简体中文**

A2X 是面向远程 Agent 的开放执行协议。你可以通过 SSH 操作 Agent，按会话共享本地工具，或委派任务，让它在断线后继续执行。

**协议 v1 · 草案**　|　[协议规范（英文）](specification/v1.md)　|　[Apache-2.0 许可证](LICENSE)

### 可以用它做什么？

| 你要开发 | 用户可以怎么用 |
| --- | --- |
| 终端客户端 | 打开远程 Agent 的原生界面，保留语法高亮、快捷键和流式输出。 |
| 本地工具集成 | 为当前会话共享一个工具。远程 Agent 发起调用，由本机客户端执行并返回结果。 |
| 任务调度器 | 在授权范围内提交任务，断线后回来取产物、查已上报的 token 用量。用户可以单独撤销调度器的权限。 |

### 试一次握手

准备 Python 3 和一台已运行 Agenux 的服务器。在仓库根目录执行下列命令，将 `alice@host` 换成你的 SSH 登录目标。远端 shell 需要能找到 `agenux` 命令。

```sh
python3 examples/discover.py ssh -T alice@host agenux stdio
```

如果服务要求 MFA，客户端会提示输入验证码。成功后会打印 Agent 类型、实例 ID 和支持的能力。如果服务器配置了 `agenux` SSH 子系统，将命令中的 SSH 部分换成 `ssh -T -s alice@host agenux` 即可。

### 开始对接

先实现 `initialize` 和 `agent.info`，再按服务端声明的能力接入终端、工具或任务。可参考 Agenux 服务端与 Janus 客户端的实现。Janus 网关还可以通过 HTTP 向标准 A2A 客户端提供委派任务接口。

A2X 的 **X** 取自 *execution*（执行）。A2X 定义终端和调度器如何获得授权、执行并跟踪任务。A2A 定义 Agent 之间如何交换消息、任务和产物。

[Python 客户端示例](examples/discover.py) · [消息帧 Schema](specification/frame.schema.json) · [A2A 协议映射](specification/v1.md#a2a-binding) · [贡献指南](CONTRIBUTING.md)
