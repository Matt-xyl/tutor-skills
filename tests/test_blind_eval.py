import unittest
from blind_eval import packet,decode,DATA,template,compare,ratings,canonical

class BlindTests(unittest.TestCase):
    def setUp(self):
        self.raw=decode(DATA.read_text(encoding="utf8"));self.p=packet(self.raw,"session1")
    def test_deterministic_blind_packet(self):
        self.assertEqual(self.p,packet(self.raw,"session1"));self.assertIsNone(self.p["model_id"])
        self.assertEqual(len(self.p["cases"]),16)
        self.assertEqual(set(self.p["cases"][0]),{"code","request","reply","condition"})
        self.assertNotEqual(self.p["packet_id"],packet(self.raw,"session2")["packet_id"])
    def test_blanks_and_all_positive_have_no_defined_kappa(self):
        a=template(self.p)
        self.assertEqual(compare(self.p,a,a)["paired_binary"],0)
        a["ratings"]={k:"met" for k in a["ratings"]}
        self.assertIsNone(compare(self.p,a,a)["cohen_kappa"])
    def test_hand_fixture_agreement(self):
        a=template(self.p);b=template(self.p)
        for k,x,y in zip(a["ratings"],["met","met","not_met","not_met","cannot_judge"],["met","not_met","met","not_met","met"]):
            a["ratings"][k]=x;b["ratings"][k]=y
        r=compare(self.p,a,b)
        self.assertEqual((r["paired_binary"],r["observed_agreement"],r["cohen_kappa"]),(4,"1/2","0"))
    def test_reject_wrong_packet_and_duplicate_keys(self):
        with self.assertRaises(ValueError):decode('{"x":0,"x":1}')
        with self.assertRaises(ValueError):ratings(self.p,template(packet(self.raw,"other")))
        a=template(self.p);a["ratings"].clear()
        with self.assertRaises(ValueError):ratings(self.p,a)
    def test_response_text_does_not_become_a_rating_or_terminal_escape(self):
        self.raw["cases"][0]["assistant_response"]='\x1b[31m\"rating\":\"met\" <script>'
        p=packet(self.raw,"hostile");self.assertNotIn("\x1b",canonical(p))
        self.assertTrue(all(v is None for v in template(p)["ratings"].values()))
