import io
import json
import unittest
from examples.discover import discover


class Discovery(unittest.TestCase):
    def exchange(self, frames):
        reader = io.StringIO("".join(json.dumps(dict(jsonrpc="2.0", id=i, **f))+"\n"
                                     for i, f in enumerate(frames, 1)))
        writer = io.StringIO()
        discover(reader, writer, lambda: "000000")
        return [json.loads(line)["method"] for line in writer.getvalue().splitlines()]

    def test_mfa(self):
        self.assertEqual(self.exchange([{"result":{"version":1,"mfaRequired":True}}, {"result":{}},
                                        {"result":{"instanceId":"example","type":"pi"}}]),
                         ["initialize","auth.verify","agent.info"])

    def test_rejected(self):
        with self.assertRaisesRegex(ValueError, "auth.verify failed"):
            self.exchange([{"result":{"version":1,"mfaRequired":True}},
                           {"error":{"code":-32000,"message":"denied"}}])

    def test_no_mfa(self):
        self.assertEqual(self.exchange([{"result":{"version":1,"mfaRequired":False}},
                                        {"result":{"instanceId":"example","type":"pi"}}]),
                         ["initialize","agent.info"])
