"""مولّد تلقائياً — مكتبة dyna_zarr_core لـ APL.

مكتبة dyna_zarr_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dyna_zarr_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DYNA_ZARR_CORE_FUNCS = {
    "دينا_زار_كور_اري": "dyna_zarr_core.Array",
    "دينا_زار_كور_اري_استيب": "dyna_zarr_core.Array.astype",
    "دينا_زار_كور_اري_افتح": "dyna_zarr_core.Array.open",
    "دينا_زار_كور_اري_افتح_اضمم": "dyna_zarr_core.Array.open_zip",
    "دينا_زار_كور_اري_اقرأ": "dyna_zarr_core.Array.read",
    "دينا_زار_كور_اري_بدّل": "dyna_zarr_core.Array.transpose",
    "دينا_زار_كور_اري_دونسامبل": "dyna_zarr_core.Array.downsample",
    "دينا_زار_كور_اري_رانك_صفّي": "dyna_zarr_core.Array.rank_filter",
    "دينا_زار_كور_اري_ريسامبل": "dyna_zarr_core.Array.resample",
    "دينا_زار_كور_اري_سكويز": "dyna_zarr_core.Array.squeeze",
    "دينا_زار_كور_اري_سيبارابل": "dyna_zarr_core.Array.separable",
    "دينا_زار_كور_اري_صفّي": "dyna_zarr_core.Array.filter",
    "دينا_زار_كور_اري_فهرس": "dyna_zarr_core.Array.index",
    "دينا_زار_كور_اري_كوريلات": "dyna_zarr_core.Array.correlate",
    "دينا_زار_كور_اري_كوست": "dyna_zarr_core.Array.cost",
    "دينا_زار_كور_اري_لابيل_تيليس": "dyna_zarr_core.Array.label_tiles",
    "دينا_زار_كور_اري_يكسباند_ديمس": "dyna_zarr_core.Array.expand_dims",
    "دينا_زار_كور_اقرأ_خطأ": "dyna_zarr_core.ReadError",
    "دينا_زار_كور_بول": "dyna_zarr_core.Pool",
    "دينا_زار_كور_بول_ذاكرة_مؤقتة_كاونتس": "dyna_zarr_core.Pool.cache_counts",
    "دينا_زار_كور_دينا_زار_كور_اري_معلومات": "dyna_zarr_core.dyna_zarr_core.array_info",
    "دينا_زار_كور_دينا_زار_كور_الوكاتور_بورج_تأخير_مس": "dyna_zarr_core.dyna_zarr_core.allocator_purge_delay_ms",
    "دينا_زار_كور_دينا_زار_كور_بوينتويس": "dyna_zarr_core.dyna_zarr_core.pointwise",
    "دينا_زار_كور_دينا_زار_كور_بوينتويس_ابلي": "dyna_zarr_core.dyna_zarr_core.pointwise_apply",
    "دينا_زار_كور_دينا_زار_كور_ريسيت_ميموري_بيك": "dyna_zarr_core.dyna_zarr_core.reset_memory_peak",
    "دينا_زار_كور_دينا_زار_كور_ستاك": "dyna_zarr_core.dyna_zarr_core.stack",
    "دينا_زار_كور_دينا_زار_كور_كونكاتينات": "dyna_zarr_core.dyna_zarr_core.concatenate",
    "دينا_زار_كور_دينا_زار_كور_ميموري_بيك": "dyna_zarr_core.dyna_zarr_core.memory_peak",
    "دينا_زار_كور_دينا_زار_كور_ميموري_ين_وس": "dyna_zarr_core.dyna_zarr_core.memory_in_use",
    "دينا_زار_كور_وريتير": "dyna_zarr_core.Writer",
    "دينا_زار_كور_وريتير_ألحق": "dyna_zarr_core.Writer.append",
    "دينا_زار_كور_وريتير_ستور": "dyna_zarr_core.Writer.store",
    "دينا_زار_كور_وريتير_فينيش_شاردس": "dyna_zarr_core.Writer.finish_shards",
    "دينا_زار_كور_وس_بيثون_مسار": "dyna_zarr_core.UsePythonPath",
}

DYNA_ZARR_CORE_CONSTS = {
    "دينا_زار_كور_اريس_فيرسيون": "dyna_zarr_core.ARRAYS_VERSION",
    "دينا_زار_كور_ترانسفورمس_فيرسيون": "dyna_zarr_core.TRANSFORMS_VERSION",
    "دينا_زار_كور_دينا_زار_كور_اريس_فيرسيون": "dyna_zarr_core.dyna_zarr_core.ARRAYS_VERSION",
    "دينا_زار_كور_دينا_زار_كور_ترانسفورمس_فيرسيون": "dyna_zarr_core.dyna_zarr_core.TRANSFORMS_VERSION",
    "دينا_زار_كور_دينا_زار_كور_فيلتيرس_فيرسيون": "dyna_zarr_core.dyna_zarr_core.FILTERS_VERSION",
    "دينا_زار_كور_فيلتيرس_فيرسيون": "dyna_zarr_core.FILTERS_VERSION",
}

IMPORT_MODULES = ['dyna_zarr_core', 'dyna_zarr_core.dyna_zarr_core']
IMPORT_CHECK = r"(?<![\w.])(?:dyna_zarr_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DYNA_ZARR_CORE_HELP = [
    "# dyna_zarr_core - مكتبة dyna_zarr_core للغة APL",
]

_DYNA_ZARR_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dyna_zarr_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DYNA_ZARR_CORE_CONSTS:
        return DYNA_ZARR_CORE_CONSTS[word]
    if word in DYNA_ZARR_CORE_FUNCS:
        return DYNA_ZARR_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DYNA_ZARR_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DYNA_ZARR_CORE_TOKEN.sub(_dyna_zarr_core_replace, text)
