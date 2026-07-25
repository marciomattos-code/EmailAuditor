import json
class JSONReport:
    @staticmethod
    def save(path,data):
        open(path,"w",encoding="utf-8").write(json.dumps(data,indent=2))
