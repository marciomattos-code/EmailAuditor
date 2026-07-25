class HTMLReport:
    @staticmethod
    def save(path,html): open(path,'w',encoding='utf-8').write(html)
