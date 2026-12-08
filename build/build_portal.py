import base64, json, pathlib
R=pathlib.Path("/home/claude/meinote")
tpl=(R/"portal.tpl.html").read_text(encoding="utf-8")
offline={
 "openers":"offline/index_openers_offline.html",
 "midshift":"offline/index_midshift_offline.html",
 "closers":"offline/index_closers_offline.html",
 "pink":"offline/index_openers_ilovechrissandra_offline.html",
}
mei={k: base64.b64encode((R/v).read_bytes()).decode() for k,v in offline.items()}
cfg={
 "allowRegister":True,
 "adminKeyHash":"76fa9fbec9f15cb26c44e068e76309694dc0a931fa140051f18911a954adcf80",
 "announceRaw":"https://raw.githubusercontent.com/castelnoleal/meinote/main/announce.json",
 "announceApi":"https://api.github.com/repos/castelnoleal/meinote/contents/announce.json",
 "announceBranch":"main",
 "accessRaw":"https://raw.githubusercontent.com/castelnoleal/meinote/main/access.json",
 "accessApi":"https://api.github.com/repos/castelnoleal/meinote/contents/access.json",
 "rawBase":"https://raw.githubusercontent.com/castelnoleal/meinote/main/offline/",
 "versionsRaw":"https://raw.githubusercontent.com/castelnoleal/meinote/main/versions.json",
 "versionsApi":"https://api.github.com/repos/castelnoleal/meinote/contents/versions.json",
 "files":{"openers":"index_openers_offline.html","midshift":"index_midshift_offline.html","closers":"index_closers_offline.html"},
 # agent-to-agent messaging lives in a SEPARATE chat-only repo (create it public).
 "chatRaw":"https://raw.githubusercontent.com/castelnoleal/meinote-chat/main/",
 "chatApi":"https://api.github.com/repos/castelnoleal/meinote-chat/contents/",
 "chatBranch":"main",
 "chatXor":"JcATttrVubyBEw7y14EiB0ZFRucUjgCg",   # obscures the chat passcode stored in key.json (keep stable)
 "chatSalt":"749f1971d996b529249980f601453520"   # obscures thread/inbox file names (keep stable)
}
out=tpl.replace("__PORTAL_CFG__", json.dumps(cfg)).replace("__PORTAL_MEI__", json.dumps(mei))
(R/"MeiNote_Portal.html").write_text(out, encoding="utf-8")
print("MeiNote_Portal.html", round(len(out)/1024/1024,2), "MB")
