#! /usr/bin/env python
# encoding: utf-8
# A part of pdfrw (https://github.com/pmaupin/pdfrw)
# Copyright (C) 2006-2017 Patrick Maupin, Austin, Texas
# MIT license -- See LICENSE.txt for details

'''
Run from the directory above like so:
python -m tests.test_findobjs
'''


from pdfrw import PdfDict, PdfName
from pdfrw.findobjs import page_per_xobj

import unittest


class TestFindObjs(unittest.TestCase):

    def test_page_per_xobj_image_only(self):
        img = PdfDict(Type=PdfName.XObject, Subtype=PdfName.Image,
                      Width=10, Height=20)
        form = PdfDict(Type=PdfName.XObject, Subtype=PdfName.Form,
                       BBox=[0, 0, 10, 20], stream='0 0 m 10 10 l S')
        pages = list(page_per_xobj([img, form], image_only=True))
        self.assertEqual(len(pages), 1)
        self.assertEqual(pages[0].Resources.XObject.MyImage, img)


def main():
    unittest.main()


if __name__ == '__main__':
    main()
