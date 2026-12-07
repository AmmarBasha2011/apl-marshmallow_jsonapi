"""مولّد تلقائياً — مكتبة marshmallow_jsonapi لـ APL.

مكتبة marshmallow_jsonapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marshmallow_jsonapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARSHMALLOW_JSONAPI_FUNCS = {
    "مارشمالو_جسونابي_ستشيما_ستشيما": "marshmallow_jsonapi.schema.Schema",
    "مارشمالو_جسونابي_ستشيما_ستشيما_تشيك_ريلاتيونس": "marshmallow_jsonapi.schema.Schema.check_relations",
    "مارشمالو_جسونابي_ستشيما_ستشيما_جلب_توب_ليفيل_لينكس": "marshmallow_jsonapi.schema.Schema.get_top_level_links",
    "مارشمالو_جسونابي_ستشيما_ستشيما_جلب_ريساورك_لينكس": "marshmallow_jsonapi.schema.Schema.get_resource_links",
    "مارشمالو_جسونابي_ستشيما_ستشيما_جينيرات_ورل": "marshmallow_jsonapi.schema.Schema.generate_url",
    "مارشمالو_جسونابي_ستشيما_ستشيما_ريندير_ميتا_دوكومينت": "marshmallow_jsonapi.schema.Schema.render_meta_document",
    "مارشمالو_جسونابي_ستشيما_ستشيما_ريندير_ينكلوديد_بيانات": "marshmallow_jsonapi.schema.Schema.render_included_data",
    "مارشمالو_جسونابي_ستشيما_ستشيما_عند_بيند_فيلد": "marshmallow_jsonapi.schema.Schema.on_bind_field",
    "مارشمالو_جسونابي_ستشيما_ستشيما_فورمات_جسون_ابي_ريسبونس": "marshmallow_jsonapi.schema.Schema.format_json_api_response",
    "مارشمالو_جسونابي_ستشيما_ستشيما_فورمات_خطأ": "marshmallow_jsonapi.schema.Schema.format_error",
    "مارشمالو_جسونابي_ستشيما_ستشيما_فورمات_عناصر": "marshmallow_jsonapi.schema.Schema.format_items",
    "مارشمالو_جسونابي_ستشيما_ستشيما_فورمات_عنصر": "marshmallow_jsonapi.schema.Schema.format_item",
    "مارشمالو_جسونابي_ستشيما_ستشيما_فورمات_يرورس": "marshmallow_jsonapi.schema.Schema.format_errors",
    "مارشمالو_جسونابي_ستشيما_ستشيما_وبتس": "marshmallow_jsonapi.schema.SchemaOpts",
    "مارشمالو_جسونابي_ستشيما_ستشيما_وراب_ريسبونس": "marshmallow_jsonapi.schema.Schema.wrap_response",
    "مارشمالو_جسونابي_ستشيما_ستشيما_ونوراب_ريكويست": "marshmallow_jsonapi.schema.Schema.unwrap_request",
    "مارشمالو_جسونابي_ستشيما_ستشيما_ونوراب_عنصر": "marshmallow_jsonapi.schema.Schema.unwrap_item",
    "مارشمالو_جسونابي_ستشيما_ستشيما_ينفليكت": "marshmallow_jsonapi.schema.Schema.inflect",
    "مارشمالو_جسونابي_فلاسك_ريلاتيونشيب": "marshmallow_jsonapi.flask.Relationship",
    "مارشمالو_جسونابي_فلاسك_ريلاتيونشيب_جلب_ريلاتيد_ورل": "marshmallow_jsonapi.flask.Relationship.get_related_url",
    "مارشمالو_جسونابي_فلاسك_ريلاتيونشيب_جلب_سيلف_ورل": "marshmallow_jsonapi.flask.Relationship.get_self_url",
    "مارشمالو_جسونابي_فلاسك_ريلاتيونشيب_جلب_ورل": "marshmallow_jsonapi.flask.Relationship.get_url",
    "مارشمالو_جسونابي_فلاسك_ستشيما": "marshmallow_jsonapi.flask.Schema",
    "مارشمالو_جسونابي_فلاسك_ستشيما_جينيرات_ورل": "marshmallow_jsonapi.flask.Schema.generate_url",
    "مارشمالو_جسونابي_فلاسك_ستشيما_وبتس": "marshmallow_jsonapi.flask.SchemaOpts",
    "مارشمالو_جسونابي_فيلدس_أساس_ريلاتيونشيب": "marshmallow_jsonapi.fields.BaseRelationship",
    "مارشمالو_جسونابي_فيلدس_دوكومينت_ميتا": "marshmallow_jsonapi.fields.DocumentMeta",
    "مارشمالو_جسونابي_فيلدس_ريساورك_ميتا": "marshmallow_jsonapi.fields.ResourceMeta",
    "مارشمالو_جسونابي_فيلدس_ريلاتيونشيب": "marshmallow_jsonapi.fields.Relationship",
    "مارشمالو_جسونابي_فيلدس_ريلاتيونشيب_جلب_ريساورك_لينكاج": "marshmallow_jsonapi.fields.Relationship.get_resource_linkage",
    "مارشمالو_جسونابي_فيلدس_ريلاتيونشيب_جلب_ريلاتيد_ورل": "marshmallow_jsonapi.fields.Relationship.get_related_url",
    "مارشمالو_جسونابي_فيلدس_ريلاتيونشيب_جلب_سيلف_ورل": "marshmallow_jsonapi.fields.Relationship.get_self_url",
    "مارشمالو_جسونابي_فيلدس_ريلاتيونشيب_ديسيرياليز": "marshmallow_jsonapi.fields.Relationship.deserialize",
    "مارشمالو_جسونابي_فيلدس_ريلاتيونشيب_سيرياليز": "marshmallow_jsonapi.fields.Relationship.serialize",
    "مارشمالو_جسونابي_فيلدس_ريلاتيونشيب_يكستراكت_قيمة": "marshmallow_jsonapi.fields.Relationship.extract_value",
    "مارشمالو_جسونابي_وتيلس_تبل": "marshmallow_jsonapi.utils.tpl",
    "مارشمالو_جسونابي_وتيلس_ريسولف_بارامس": "marshmallow_jsonapi.utils.resolve_params",
    "مارشمالو_جسونابي_يكسيبتيونس_جسونابي_خطأ": "marshmallow_jsonapi.exceptions.JSONAPIError",
    "مارشمالو_جسونابي_يكسيبتيونس_ينكوريكت_نوع_خطأ": "marshmallow_jsonapi.exceptions.IncorrectTypeError",
}

MARSHMALLOW_JSONAPI_CONSTS = {
    "مارشمالو_جسونابي_ستشيما_ID": "marshmallow_jsonapi.schema.ID",
    "مارشمالو_جسونابي_ستشيما_TYPE": "marshmallow_jsonapi.schema.TYPE",
}

IMPORT_MODULES = ['marshmallow_jsonapi', 'marshmallow_jsonapi.exceptions', 'marshmallow_jsonapi.fields', 'marshmallow_jsonapi.flask', 'marshmallow_jsonapi.schema', 'marshmallow_jsonapi.utils']
IMPORT_CHECK = r"(?<![\w.])(?:marshmallow_jsonapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARSHMALLOW_JSONAPI_HELP = [
    "# marshmallow_jsonapi - مكتبة marshmallow_jsonapi للغة APL",
]

_MARSHMALLOW_JSONAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marshmallow_jsonapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARSHMALLOW_JSONAPI_CONSTS:
        return MARSHMALLOW_JSONAPI_CONSTS[word]
    if word in MARSHMALLOW_JSONAPI_FUNCS:
        return MARSHMALLOW_JSONAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARSHMALLOW_JSONAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARSHMALLOW_JSONAPI_TOKEN.sub(_marshmallow_jsonapi_replace, text)
