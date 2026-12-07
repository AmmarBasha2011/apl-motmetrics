"""مولّد تلقائياً — مكتبة motmetrics لـ APL.

مكتبة motmetrics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية motmetrics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOTMETRICS_FUNCS = {
    "موتميتريكس_ابس_يفال_ديتراك_بارس_ارجس": "motmetrics.apps.eval_detrac.parse_args",
    "موتميتريكس_ابس_يفال_ديتراك_كومبار_داتافراميس": "motmetrics.apps.eval_detrac.compare_dataframes",
    "موتميتريكس_ابس_يفال_ديتراك_مين": "motmetrics.apps.eval_detrac.main",
    "موتميتريكس_ابس_يفال_موتشالينج_بارس_ارجس": "motmetrics.apps.eval_motchallenge.parse_args",
    "موتميتريكس_ابس_يفال_موتشالينج_كومبار_داتافراميس": "motmetrics.apps.eval_motchallenge.compare_dataframes",
    "موتميتريكس_ابس_يفال_موتشالينج_مين": "motmetrics.apps.eval_motchallenge.main",
    "موتميتريكس_ابس_يفالوات_تراكينج_بارس_ارجس": "motmetrics.apps.evaluateTracking.parse_args",
    "موتميتريكس_ابس_يفالوات_تراكينج_بارس_سيكوينسيس": "motmetrics.apps.evaluateTracking.parseSequences",
    "موتميتريكس_ابس_يفالوات_تراكينج_جينيرات_سكيبيد_GT": "motmetrics.apps.evaluateTracking.generateSkippedGT",
    "موتميتريكس_ابس_يفالوات_تراكينج_كومبار_داتافراميس": "motmetrics.apps.evaluateTracking.compare_dataframes",
    "موتميتريكس_ابس_يفالوات_تراكينج_مين": "motmetrics.apps.evaluateTracking.main",
    "موتميتريكس_بريبروسيس_بريبروسيس_نتيجة": "motmetrics.preprocess.preprocessResult",
    "موتميتريكس_ديستانسيس_بوكسياو": "motmetrics.distances.boxiou",
    "موتميتريكس_ديستانسيس_ريكت_أدنى_أقصى": "motmetrics.distances.rect_min_max",
    "موتميتريكس_ديستانسيس_نورم_2_سكواريد_ماتريكس": "motmetrics.distances.norm2squared_matrix",
    "موتميتريكس_ديستانسيس_ياو_ماتريكس": "motmetrics.distances.iou_matrix",
    "موتميتريكس_لاب_أضف_يكسبينسيف_يدجيس": "motmetrics.lap.add_expensive_edges",
    "موتميتريكس_لاب_جد_سكال_فور_ينتيجير_ابروكسيماتيون": "motmetrics.lap.find_scale_for_integer_approximation",
    "موتميتريكس_لاب_ضبط_افتراضي_سولفير": "motmetrics.lap.set_default_solver",
    "موتميتريكس_لاب_لسا_سولف_سيبي": "motmetrics.lap.lsa_solve_scipy",
    "موتميتريكس_لاب_لسا_سولف_لابجف": "motmetrics.lap.lsa_solve_lapjv",
    "موتميتريكس_لاب_لسا_سولف_لابسولفير": "motmetrics.lap.lsa_solve_lapsolver",
    "موتميتريكس_لاب_لسا_سولف_مونكريس": "motmetrics.lap.lsa_solve_munkres",
    "موتميتريكس_لاب_لسا_سولف_ورتولس": "motmetrics.lap.lsa_solve_ortools",
    "موتميتريكس_لاب_لينير_مجموع_اسيجنمينت": "motmetrics.lap.linear_sum_assignment",
    "موتميتريكس_ماث_وتيل_كويت_ديفيد": "motmetrics.math_util.quiet_divide",
    "موتميتريكس_موت_MOT_اكومولاتور": "motmetrics.mot.MOTAccumulator",
    "موتميتريكس_موت_MOT_اكومولاتور_جديد_يفينت_داتافرام": "motmetrics.mot.MOTAccumulator.new_event_dataframe",
    "موتميتريكس_موت_MOT_اكومولاتور_جديد_يفينت_داتافرام_ويث_بيانات": "motmetrics.mot.MOTAccumulator.new_event_dataframe_with_data",
    "موتميتريكس_موت_MOT_اكومولاتور_حدّث": "motmetrics.mot.MOTAccumulator.update",
    "موتميتريكس_موت_MOT_اكومولاتور_ريسيت": "motmetrics.mot.MOTAccumulator.reset",
    "موتميتريكس_موت_MOT_اكومولاتور_ميرج_اناليسيس": "motmetrics.mot.MOTAccumulator.merge_analysis",
    "موتميتريكس_موت_MOT_اكومولاتور_ميرج_يفينت_داتافراميس": "motmetrics.mot.MOTAccumulator.merge_event_dataframes",
    "موتميتريكس_ميتريكس_إنشاء": "motmetrics.metrics.create",
    "موتميتريكس_ميتريكس_بارتيالي_تراكيد": "motmetrics.metrics.partially_tracked",
    "موتميتريكس_ميتريكس_بريد_فريكوينسيس": "motmetrics.metrics.pred_frequencies",
    "موتميتريكس_ميتريكس_بريسيسيون": "motmetrics.metrics.precision",
    "موتميتريكس_ميتريكس_بريسيسيون_م": "motmetrics.metrics.precision_m",
    "موتميتريكس_ميتريكس_بيانات_فرام_طبّق": "motmetrics.metrics.DataFrameMap",
    "موتميتريكس_ميتريكس_تراك_راتيوس": "motmetrics.metrics.track_ratios",
    "موتميتريكس_ميتريكس_جلب_سيمبل_أضف": "motmetrics.metrics.getSimpleAdd",
    "موتميتريكس_ميتريكس_ريكال": "motmetrics.metrics.recall",
    "موتميتريكس_ميتريكس_ريكال_م": "motmetrics.metrics.recall_m",
    "موتميتريكس_ميتريكس_موتا": "motmetrics.metrics.mota",
    "موتميتريكس_ميتريكس_موتا_م": "motmetrics.metrics.mota_m",
    "موتميتريكس_ميتريكس_موتب": "motmetrics.metrics.motp",
    "موتميتريكس_ميتريكس_موتب_م": "motmetrics.metrics.motp_m",
    "موتميتريكس_ميتريكس_موستلي_تراكيد": "motmetrics.metrics.mostly_tracked",
    "موتميتريكس_ميتريكس_موستلي_لوست": "motmetrics.metrics.mostly_lost",
    "موتميتريكس_ميتريكس_ميتريكس_هوست": "motmetrics.metrics.MetricsHost",
    "موتميتريكس_ميتريكس_ميتريكس_هوست_ريجيستير": "motmetrics.metrics.MetricsHost.register",
    "موتميتريكس_ميتريكس_ميتريكس_هوست_قائمة_ميتريكس": "motmetrics.metrics.MetricsHost.list_metrics",
    "موتميتريكس_ميتريكس_ميتريكس_هوست_قائمة_ميتريكس_ماركدون": "motmetrics.metrics.MetricsHost.list_metrics_markdown",
    "موتميتريكس_ميتريكس_ميتريكس_هوست_كومبوت": "motmetrics.metrics.MetricsHost.compute",
    "موتميتريكس_ميتريكس_ميتريكس_هوست_كومبوت_كثير": "motmetrics.metrics.MetricsHost.compute_many",
    "موتميتريكس_ميتريكس_ميتريكس_هوست_كومبوت_وفيرال": "motmetrics.metrics.MetricsHost.compute_overall",
    "موتميتريكس_ميتريكس_نوم_اسيند": "motmetrics.metrics.num_ascend",
    "موتميتريكس_ميتريكس_نوم_بريديكتيونس": "motmetrics.metrics.num_predictions",
    "موتميتريكس_ميتريكس_نوم_ترانسفير": "motmetrics.metrics.num_transfer",
    "موتميتريكس_ميتريكس_نوم_خطأ_بوسيتيفيس": "motmetrics.metrics.num_false_positives",
    "موتميتريكس_ميتريكس_نوم_ديتيكتيونس": "motmetrics.metrics.num_detections",
    "موتميتريكس_ميتريكس_نوم_سويتشيس": "motmetrics.metrics.num_switches",
    "موتميتريكس_ميتريكس_نوم_فراجمينتاتيونس": "motmetrics.metrics.num_fragmentations",
    "موتميتريكس_ميتريكس_نوم_فراميس": "motmetrics.metrics.num_frames",
    "موتميتريكس_ميتريكس_نوم_فريد_وبجيكتس": "motmetrics.metrics.num_unique_objects",
    "موتميتريكس_ميتريكس_نوم_مطابقات": "motmetrics.metrics.num_matches",
    "موتميتريكس_ميتريكس_نوم_ميجرات": "motmetrics.metrics.num_migrate",
    "موتميتريكس_ميتريكس_نوم_ميسيس": "motmetrics.metrics.num_misses",
    "موتميتريكس_ميتريكس_نوم_وبجيكتس": "motmetrics.metrics.num_objects",
    "موتميتريكس_ميتريكس_وبج_فريكوينسيس": "motmetrics.metrics.obj_frequencies",
    "موتميتريكس_ميتريكس_يد_جلوبال_اسيجنمينت": "motmetrics.metrics.id_global_assignment",
    "موتميتريكس_ميتريكس_يدب": "motmetrics.metrics.idp",
    "موتميتريكس_ميتريكس_يدب_م": "motmetrics.metrics.idp_m",
    "موتميتريكس_ميتريكس_يدتب": "motmetrics.metrics.idtp",
    "موتميتريكس_ميتريكس_يدر": "motmetrics.metrics.idr",
    "موتميتريكس_ميتريكس_يدر_م": "motmetrics.metrics.idr_m",
    "موتميتريكس_ميتريكس_يدف_1": "motmetrics.metrics.idf1",
    "موتميتريكس_ميتريكس_يدف_1_م": "motmetrics.metrics.idf1_m",
    "موتميتريكس_ميتريكس_يدفب": "motmetrics.metrics.idfp",
    "موتميتريكس_ميتريكس_يدفن": "motmetrics.metrics.idfn",
    "موتميتريكس_ميتريكس_يفينتس_إلى_دف_طبّق": "motmetrics.metrics.events_to_df_map",
    "موتميتريكس_ميتريكس_يكستراكت_كاونتس_فروم_دف_طبّق": "motmetrics.metrics.extract_counts_from_df_map",
    "موتميتريكس_وتيلس_CLEAR_MOT_M": "motmetrics.utils.CLEAR_MOT_M",
    "موتميتريكس_وتيلس_كومبار_إلى_جراوندتروث": "motmetrics.utils.compare_to_groundtruth",
    "موتميتريكس_يو_حمّل_ديتراك_كسمل": "motmetrics.io.load_detrac_xml",
    "موتميتريكس_يو_حمّل_ديتراك_مات": "motmetrics.io.load_detrac_mat",
    "موتميتريكس_يو_حمّل_فاتيكتكست": "motmetrics.io.load_vatictxt",
    "موتميتريكس_يو_حمّل_موتشالينج": "motmetrics.io.load_motchallenge",
    "موتميتريكس_يو_ريندير_سوماري": "motmetrics.io.render_summary",
    "موتميتريكس_يو_فورمات": "motmetrics.io.Format",
    "موتميتريكس_يو_لودتكست": "motmetrics.io.loadtxt",
}

MOTMETRICS_CONSTS = {
}

IMPORT_MODULES = ['motmetrics', 'motmetrics.apps.eval_detrac', 'motmetrics.apps.eval_motchallenge', 'motmetrics.apps.evaluateTracking', 'motmetrics.distances', 'motmetrics.io', 'motmetrics.lap', 'motmetrics.math_util', 'motmetrics.metrics', 'motmetrics.mot', 'motmetrics.preprocess', 'motmetrics.utils']
IMPORT_CHECK = r"(?<![\w.])(?:motmetrics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOTMETRICS_HELP = [
    "# motmetrics - مكتبة motmetrics للغة APL",
]

_MOTMETRICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _motmetrics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOTMETRICS_CONSTS:
        return MOTMETRICS_CONSTS[word]
    if word in MOTMETRICS_FUNCS:
        return MOTMETRICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOTMETRICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOTMETRICS_TOKEN.sub(_motmetrics_replace, text)
