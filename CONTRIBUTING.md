# Contributing

Describe the interoperability problem, affected peers and compatibility impact. For a wire change, update the specification and include a request/response example plus a positive or rejection test. Existing v1 method semantics should remain compatible. New optional profiles must document discovery and behavior when unsupported. Breaking changes require a new negotiated wire version.

Run `python3 -m unittest discover -s tests` from this repository. Keep credentials and captured private session content out of examples and reports.
