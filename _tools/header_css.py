# 헤더/서브메뉴를 Figma Header 컴포넌트대로 바꾼다. 사이트 CSS와 오프라인 zip CSS에 같이 적용.
import re

HEADER = """/* 헤더 하위 메뉴 (Figma Header 컴포넌트): 단어에 마우스를 올리면 초록 바가 열림 */
.gdr-header{gap:38px}
.gdr-header__nav{gap:22px}
.gdr-header__link{justify-content:center}
.gdr-header__nav>:nth-child(1) .gdr-header__link{min-width:28px}
.gdr-header__nav>:nth-child(2) .gdr-header__link{min-width:60px}
.gdr-header__nav>:nth-child(3){min-width:52px}
.gdr-header__nav>:nth-child(4){min-width:78px}
.gdr-header__item { display: flex; align-items: center; height: 80px; }
.gdr-header__menu { position: absolute; top: 80px; left: 0; right: 0; height: 42px; padding: 0 40px 0 160px; background: #5b8e7a; display: none; align-items: center; gap: 18px; z-index: 60; }
.gdr-header__item:hover .gdr-header__menu, .gdr-header__item:focus-within .gdr-header__menu { display: flex; }
.gdr-header__menu a { display: flex; align-items: center; height: 42px; font-size: 14px; line-height: 17px; font-weight: 200; color: #fff; white-space: nowrap; text-decoration: none; }
.gdr-header__menu a:hover, .gdr-header__menu a:focus-visible { font-weight: 700; }
@media (max-width: 720px) { .gdr-header__item { height: 64px; } .gdr-header__menu { display: none !important; } .gdr-header{gap:16px} .gdr-header__nav{gap:16px} .gdr-header__nav>*, .gdr-header__nav .gdr-header__link{min-width:0!important} }
@media (max-width: 520px) { .gdr-header__nav{gap:12px} }

/* 서브페이지: 선택된 메뉴만 굵은 초록, 나머지는 회색 */
.gdr-header--sub .gdr-header__link { color: #737373; font-weight: 400; }
.gdr-header--sub .gdr-header__link.is-active { color: #005031; font-weight: 600; font-size: 16px; }
.gdr-header__link:hover, .gdr-header__item:hover>.gdr-header__link, .gdr-header__link:focus-visible { color: #005031; font-weight: 700; font-size: 16px; }
@media (max-width: 520px) { .gdr-header__link:hover, .gdr-header__item:hover>.gdr-header__link, .gdr-header--sub .gdr-header__link.is-active { font-size: 13px; } }

"""

SUBNAV = """/* 하위 메뉴(서브페이지) 바 */
.gdr-subnav{position:sticky;top:80px;z-index:49;background:#5b8e7a;font-family:"Pretendard Variable",Pretendard,sans-serif}
.gdr-subnav__in{height:42px;padding:0 40px 0 160px;display:flex;align-items:center;gap:18px}
.gdr-subnav a{display:flex;align-items:center;height:42px;font-size:14px;line-height:17px;font-weight:200;color:#fff;text-decoration:none;white-space:nowrap}
.gdr-subnav a:hover,.gdr-subnav a.is-active{font-weight:700}
@media (max-width:720px){.gdr-subnav__in{padding:0 16px;gap:18px;overflow-x:auto}.gdr-subnav a{font-size:13px}}
"""

def apply(css):
    css = css.replace('\r\n', '\n')
    css, a = re.subn(r'/\* 헤더 하위 메뉴.*?(?=/\* Pretendard)', lambda m: HEADER, css, flags=re.S)
    css, b = re.subn(r'/\* 하위 메뉴\(서브페이지\) 바 \*/.*?@media \(max-width:720px\)\{\.gdr-subnav__in[^\n]*\n', lambda m: SUBNAV, css, flags=re.S)
    assert a == 1 and b == 1, (a, b)
    return css
