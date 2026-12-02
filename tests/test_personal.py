from pathlib import Path
import shutil
import subprocess
import unittest


class Personal(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node needed for JS rule checks")
    def test_session_rules(self):
        page = (Path(__file__).resolve().parents[1]/"personal.html").read_text(encoding="utf8")
        logic = page.split("<script>")[1].split('click("maps",')[0]
        checks = """
const check=require('node:assert/strict');
check.throws(()=>mapsURL("https://www.google.com.evil.test/maps/"));
check.throws(()=>mapsURL("javascript:alert(1)"));
check.throws(()=>mapsURL("https://user@www.google.com/maps"));
check.match(mapsURL("Bookshop Paris"), /Bookshop%20Paris/);
check.equal(mapsURL("https://maps.app.goo.gl/abc"),"https://maps.app.goo.gl/abc");
check.throws(()=>parse("6 | bad"));
check.equal(parse("not helpful").tone,3);
check.equal(parse("good but slow").tone,1);
const result=summarize(["5 | + helpful staff","- slow service","3 |"].map(parse));
check.equal(result.n,3);
check.equal(result.sum/result.rated,4);
check.equal(result.counts[0],2);
check.deepEqual(result.tone,[1,0,1,1]);
"""
        subprocess.run(["node"], input=(logic+checks).encode(), check=True)
