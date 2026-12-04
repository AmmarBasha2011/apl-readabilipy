"""مولّد تلقائياً — مكتبة readabilipy لـ APL.

مكتبة readabilipy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية readabilipy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

READABILIPY_FUNCS = {
    "ريدابيليبي_سيمبل_تري_سيمبل_تري_فروم_هتمل_نص": "readabilipy.simple_tree.simple_tree_from_html_string",
    "ريدابيليبي_سيمبل_جسون_أضف_كونتينت_ديجيست": "readabilipy.simple_json.add_content_digest",
    "ريدابيليبي_سيمبل_جسون_أضف_نود_ينديكسيس": "readabilipy.simple_json.add_node_indexes",
    "ريدابيليبي_سيمبل_جسون_بلين_كونتينت": "readabilipy.simple_json.plain_content",
    "ريدابيليبي_سيمبل_جسون_بلين_نص_ليف_نود": "readabilipy.simple_json.plain_text_leaf_node",
    "ريدابيليبي_سيمبل_جسون_بلين_يليمينت": "readabilipy.simple_json.plain_element",
    "ريدابيليبي_سيمبل_جسون_بلين_يليمينتس": "readabilipy.simple_json.plain_elements",
    "ريدابيليبي_سيمبل_جسون_سيمبل_جسون_فروم_هتمل_نص": "readabilipy.simple_json.simple_json_from_html_string",
    "ريدابيليبي_سيمبل_جسون_كونتينت_ديجيست": "readabilipy.simple_json.content_digest",
    "ريدابيليبي_سيمبل_جسون_هاف_نود": "readabilipy.simple_json.have_node",
    "ريدابيليبي_سيمبل_جسون_هل_ليف": "readabilipy.simple_json.is_leaf",
    "ريدابيليبي_سيمبل_جسون_هل_نص": "readabilipy.simple_json.is_text",
    "ريدابيليبي_سيمبل_جسون_هل_نون_برينتينج": "readabilipy.simple_json.is_non_printing",
    "ريدابيليبي_سيمبل_جسون_يكستراكت_نص_بلوكس_اس_بلين_نص": "readabilipy.simple_json.extract_text_blocks_as_plain_text",
    "ريدابيليبي_سيمبل_جسون_يكستراكت_نص_بلوكس_جس": "readabilipy.simple_json.extract_text_blocks_js",
    "ريدابيليبي_سيمبليفيرس_نص_ستريب_كونترول_تشاراكتيرس": "readabilipy.simplifiers.text.strip_control_characters",
    "ريدابيليبي_سيمبليفيرس_نص_ستريب_هتمل_وهيتيسباك": "readabilipy.simplifiers.text.strip_html_whitespace",
    "ريدابيليبي_سيمبليفيرس_نص_نورماليس_نص": "readabilipy.simplifiers.text.normalise_text",
    "ريدابيليبي_سيمبليفيرس_نص_نورماليس_ونيكود": "readabilipy.simplifiers.text.normalise_unicode",
    "ريدابيليبي_سيمبليفيرس_نص_نورماليس_وهيتيسباك": "readabilipy.simplifiers.text.normalise_whitespace",
    "ريدابيليبي_سيمبليفيرس_هتمل_أدرج_باراجراف_بريكس": "readabilipy.simplifiers.html.insert_paragraph_breaks",
    "ريدابيليبي_سيمبليفيرس_هتمل_احذف_بلاكليست": "readabilipy.simplifiers.html.remove_blacklist",
    "ريدابيليبي_سيمبليفيرس_هتمل_احذف_ميتاداتا": "readabilipy.simplifiers.html.remove_metadata",
    "ريدابيليبي_سيمبليفيرس_هتمل_احذف_يمبتي_سترينجس_اند_يليمينتس": "readabilipy.simplifiers.html.remove_empty_strings_and_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_بروسيس_سبيسيال_يليمينتس": "readabilipy.simplifiers.html.process_special_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_بروسيس_ونكنون_يليمينتس": "readabilipy.simplifiers.html.process_unknown_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_بلوك_ليفيل_وهيتيليست": "readabilipy.simplifiers.html.block_level_whitelist",
    "ريدابيليبي_سيمبليفيرس_هتمل_ريكورسيفيلي_برون_يليمينتس": "readabilipy.simplifiers.html.recursively_prune_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_سبيسيال_يليمينتس": "readabilipy.simplifiers.html.special_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_ستروكتورال_يليمينتس": "readabilipy.simplifiers.html.structural_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_ستريب_اتريبوتيس": "readabilipy.simplifiers.html.strip_attributes",
    "ريدابيليبي_سيمبليفيرس_هتمل_كنون_يليمينتس": "readabilipy.simplifiers.html.known_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_كونسوليدات_نص": "readabilipy.simplifiers.html.consolidate_text",
    "ريدابيليبي_سيمبليفيرس_هتمل_لينيبريك_يليمينتس": "readabilipy.simplifiers.html.linebreak_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_ميتاداتا_يليمينتس": "readabilipy.simplifiers.html.metadata_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_نورماليس_سترينجس": "readabilipy.simplifiers.html.normalise_strings",
    "ريدابيليبي_سيمبليفيرس_هتمل_وراب_بار_نص": "readabilipy.simplifiers.html.wrap_bare_text",
    "ريدابيليبي_سيمبليفيرس_هتمل_ونوراب_يليمينتس": "readabilipy.simplifiers.html.unwrap_elements",
    "ريدابيليبي_سيمبليفيرس_هتمل_ونيست_باراجرافس": "readabilipy.simplifiers.html.unnest_paragraphs",
    "ريدابيليبي_سيمبليفيرس_هتمل_يليمينتس_إلى_احذف": "readabilipy.simplifiers.html.elements_to_delete",
    "ريدابيليبي_سيمبليفيرس_هتمل_يليمينتس_إلى_ريبلاك_ويث_كونتينتس": "readabilipy.simplifiers.html.elements_to_replace_with_contents",
    "ريدابيليبي_وتيلس_تشدير": "readabilipy.utils.chdir",
    "ريدابيليبي_وتيلس_شغّل_نبم_ينستال": "readabilipy.utils.run_npm_install",
    "ريدابيليبي_وتيلس_هاف_نبم": "readabilipy.utils.have_npm",
    "ريدابيليبي_يكستراكتورس_يكستراكت_يليمينت_يكستراكت_يليمينت": "readabilipy.extractors.extract_element.extract_element",
}

READABILIPY_CONSTS = {
}

IMPORT_MODULES = ['readabilipy', 'readabilipy.extractors.extract_date', 'readabilipy.extractors.extract_element', 'readabilipy.extractors.extract_title', 'readabilipy.simple_json', 'readabilipy.simple_tree', 'readabilipy.simplifiers.html', 'readabilipy.simplifiers.text', 'readabilipy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:readabilipy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

READABILIPY_HELP = [
    "# readabilipy - مكتبة readabilipy للغة APL",
]

_READABILIPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _readabilipy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in READABILIPY_CONSTS:
        return READABILIPY_CONSTS[word]
    if word in READABILIPY_FUNCS:
        return READABILIPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def READABILIPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _READABILIPY_TOKEN.sub(_readabilipy_replace, text)
