import argparse
import json
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree

OFFICE = {'.docx':'word/document.xml', '.xlsx':'xl/workbook.xml', '.pptx':'ppt/presentation.xml'}

def check(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError('文件不存在或为空')
    ext = path.suffix.lower()
    if ext == '.json':
        with path.open('rb') as stream:
            json.load(stream)
        return 'JSON 可解析'
    if ext in OFFICE or ext == '.zip':
        with ZipFile(path) as archive:
            damaged = archive.testzip()
            if damaged:
                raise ValueError('损坏条目 ' + damaged)
            if ext in OFFICE:
                for name in ('[Content_Types].xml', OFFICE[ext]):
                    ElementTree.fromstring(archive.read(name))
                return '压缩校验和主要 XML 解析通过'
            return 'ZIP 校验通过'
    return '仅确认存在且非空'

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('files', nargs='+', type=Path)
    failed = False
    for path in parser.parse_args().files:
        try:
            print(path, check(path))
        except Exception as error:
            print(path, '失败', error)
            failed = True
    raise SystemExit(int(failed))
