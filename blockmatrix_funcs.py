"""مولّد تلقائياً — مكتبة blockmatrix لـ APL.

مكتبة blockmatrix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blockmatrix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLOCKMATRIX_FUNCS = {
    "بلوكماتريكس_بلوكماتريكس_باندينج_تابير_فاكتوري": "blockmatrix.blockmatrix.banding_taper_factory",
    "بلوكماتريكس_بلوكماتريكس_بلوك_باسيد": "blockmatrix.blockmatrix.BlockBased",
    "بلوكماتريكس_بلوكماتريكس_بلوك_باسيد_بلوك_ديمس": "blockmatrix.blockmatrix.BlockBased.block_dims",
    "بلوكماتريكس_بلوكماتريكس_بلوك_باسيد_سواب_بريمينيس": "blockmatrix.blockmatrix.BlockBased.swap_primeness",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ليفينسون": "blockmatrix.blockmatrix.block_levinson",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ماتريكس": "blockmatrix.blockmatrix.BlockMatrix",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ماتريكس_جلب_بلوك": "blockmatrix.blockmatrix.BlockMatrix.get_block",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ماتريكس_جلب_بلوك_دياجونال": "blockmatrix.blockmatrix.BlockMatrix.get_block_diagonal",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ماتريكس_سواب_بريمينيس": "blockmatrix.blockmatrix.BlockMatrix.swap_primeness",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ماتريكس_ضبط_بلوك": "blockmatrix.blockmatrix.BlockMatrix.set_block",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ماتريكس_ضبط_بلوك_دياجونال": "blockmatrix.blockmatrix.BlockMatrix.set_block_diagonal",
    "بلوكماتريكس_بلوكماتريكس_بلوك_ماتريكس_ضبط_بلوك_دياجونال_بلوكمات": "blockmatrix.blockmatrix.BlockMatrix.set_block_diagonal_blockmat",
    "بلوكماتريكس_بلوكماتريكس_تشيك": "blockmatrix.blockmatrix.check",
    "بلوكماتريكس_بلوكماتريكس_تو_دومين_بيانات": "blockmatrix.blockmatrix.TwoDomainData",
    "بلوكماتريكس_بلوكماتريكس_تو_دومين_بيانات_جلب_بلوك_فيك": "blockmatrix.blockmatrix.TwoDomainData.get_block_vec",
    "بلوكماتريكس_بلوكماتريكس_تو_دومين_بيانات_جلب_بوليد_شيفت_فيك": "blockmatrix.blockmatrix.TwoDomainData.get_pooled_shift_vec",
    "بلوكماتريكس_بلوكماتريكس_تو_دومين_بيانات_جلب_سوابيد_بيانات": "blockmatrix.blockmatrix.TwoDomainData.get_swapped_data",
    "بلوكماتريكس_بلوكماتريكس_تو_دومين_بيانات_جلب_فلاتينيد": "blockmatrix.blockmatrix.TwoDomainData.get_flattened",
    "بلوكماتريكس_بلوكماتريكس_تو_دومين_بيانات_سواب_بريمينيس": "blockmatrix.blockmatrix.TwoDomainData.swap_primeness",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات": "blockmatrix.blockmatrix.SpatioTemporalData",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات_بول_وقت_ينديبيندينت": "blockmatrix.blockmatrix.SpatioTemporalData.pool_time_independent",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات_جلب_تشانيل_فيك": "blockmatrix.blockmatrix.SpatioTemporalData.get_channel_vec",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات_جلب_تيمبورال_سكم": "blockmatrix.blockmatrix.SpatioTemporalData.get_temporal_scm",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات_جلب_جلوبال_سكم": "blockmatrix.blockmatrix.SpatioTemporalData.get_global_scm",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات_جلب_سباتيال_سكم": "blockmatrix.blockmatrix.SpatioTemporalData.get_spatial_scm",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات_جلب_سباتيال_كروسكوف": "blockmatrix.blockmatrix.SpatioTemporalData.get_spatial_crosscov",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_بيانات_فروم_ستاكيد_تشانيل_بريم": "blockmatrix.blockmatrix.SpatioTemporalData.from_stacked_channel_prime",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس": "blockmatrix.blockmatrix.SpatioTemporalMatrix",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس_باند_وفدياجونالس": "blockmatrix.blockmatrix.SpatioTemporalMatrix.band_offdiagonals",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس_تابير_بلوكس": "blockmatrix.blockmatrix.SpatioTemporalMatrix.taper_blocks",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس_تابير_وفدياجونالس": "blockmatrix.blockmatrix.SpatioTemporalMatrix.taper_offdiagonals",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس_جلب_تشانيل_بلوك": "blockmatrix.blockmatrix.SpatioTemporalMatrix.get_channel_block",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس_ضبط_تشانيل_بلوك": "blockmatrix.blockmatrix.SpatioTemporalMatrix.set_channel_block",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس_فورك_تويبليتز_وفدياجونالس": "blockmatrix.blockmatrix.SpatioTemporalMatrix.force_toeplitz_offdiagonals",
    "بلوكماتريكس_بلوكماتريكس_سباتيو_تيمبورال_ماتريكس_ينفيرت": "blockmatrix.blockmatrix.SpatioTemporalMatrix.invert",
    "بلوكماتريكس_بلوكماتريكس_فورتران_بلوك_ليفينسون": "blockmatrix.blockmatrix.fortran_block_levinson",
    "بلوكماتريكس_بلوكماتريكس_فورتران_كوف_متوسط_ترانسفورماتيون": "blockmatrix.blockmatrix.fortran_cov_mean_transformation",
    "بلوكماتريكس_بلوكماتريكس_كالك_سكم": "blockmatrix.blockmatrix.calc_scm",
    "بلوكماتريكس_بلوكماتريكس_لينير_تابير": "blockmatrix.blockmatrix.linear_taper",
    "بلوكماتريكس_بلوكماتريكس_ماتريكس_بروبيرتي": "blockmatrix.blockmatrix.MatrixProperty",
}

BLOCKMATRIX_CONSTS = {
}

IMPORT_MODULES = ['blockmatrix', 'blockmatrix.blockmatrix']
IMPORT_CHECK = r"(?<![\w.])(?:blockmatrix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLOCKMATRIX_HELP = [
    "# blockmatrix - مكتبة blockmatrix للغة APL",
]

_BLOCKMATRIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blockmatrix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLOCKMATRIX_CONSTS:
        return BLOCKMATRIX_CONSTS[word]
    if word in BLOCKMATRIX_FUNCS:
        return BLOCKMATRIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLOCKMATRIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLOCKMATRIX_TOKEN.sub(_blockmatrix_replace, text)
