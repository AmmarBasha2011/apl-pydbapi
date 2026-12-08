"""مولّد تلقائياً — مكتبة pydbapi لـ APL.

مكتبة pydbapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydbapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDBAPI_FUNCS = {
    "بيدبابي_ابي_بيدبابيماجيك_بيدبابي_ماجيكس": "pydbapi.api.pydbapimagic.PydbapiMagics",
    "بيدبابي_ابي_بيدبابيماجيك_بيدبابي_ماجيكس_بيدبابي": "pydbapi.api.pydbapimagic.PydbapiMagics.pydbapi",
    "بيدبابي_ابي_بيدبابيماجيك_بيدبابي_ماجيكس_دبكونفيج": "pydbapi.api.pydbapimagic.PydbapiMagics.dbconfig",
    "بيدبابي_ابي_بيدبابيماجيك_حمّل_يبيثون_يكستينسيون": "pydbapi.api.pydbapimagic.load_ipython_extension",
    "بيدبابي_ابي_بيدبابيماجيك_ريجيستير_ماجيك": "pydbapi.api.pydbapimagic.register_magic",
    "بيدبابي_ابي_ترينو_ترينو_DB": "pydbapi.api.trino.TrinoDB",
    "بيدبابي_ابي_ترينو_ترينو_DB_أدرج": "pydbapi.api.trino.TrinoDB.insert",
    "بيدبابي_ابي_ترينو_ترينو_DB_إنشاء": "pydbapi.api.trino.TrinoDB.create",
    "بيدبابي_ابي_ترينو_ترينو_DB_التير_تابليكول": "pydbapi.api.trino.TrinoDB.alter_tablecol",
    "بيدبابي_ابي_ترينو_ترينو_DB_جلب_كون": "pydbapi.api.trino.TrinoDB.get_conn",
    "بيدبابي_ابي_ترينو_ترينو_DB_جلب_ينستانك": "pydbapi.api.trino.TrinoDB.get_instance",
    "بيدبابي_ابي_ترينو_ترينو_DB_كور_كولومنس": "pydbapi.api.trino.TrinoDB.cur_columns",
    "بيدبابي_ابي_ترينو_سقل_ترينو_كومبيل": "pydbapi.api.trino.SqlTrinoCompile",
    "بيدبابي_ابي_ترينو_سقل_ترينو_كومبيل_إنشاء": "pydbapi.api.trino.SqlTrinoCompile.create",
    "بيدبابي_ابي_ترينو_سقل_ترينو_كومبيل_إنشاء_قسّم": "pydbapi.api.trino.SqlTrinoCompile.create_partition",
    "بيدبابي_ابي_ترينو_سقل_ترينو_كومبيل_تابل_بروبيرتيس": "pydbapi.api.trino.SqlTrinoCompile.table_properties",
    "بيدبابي_ابي_ريدشيفت_ريدشيفت_DB": "pydbapi.api.redshift.RedshiftDB",
    "بيدبابي_ابي_ريدشيفت_ريدشيفت_DB_إنشاء": "pydbapi.api.redshift.RedshiftDB.create",
    "بيدبابي_ابي_ريدشيفت_ريدشيفت_DB_جلب_كون": "pydbapi.api.redshift.RedshiftDB.get_conn",
    "بيدبابي_ابي_ريدشيفت_ريدشيفت_DB_جلب_ينستانك": "pydbapi.api.redshift.RedshiftDB.get_instance",
    "بيدبابي_ابي_ريدشيفت_سقل_ريدشيفت_كومبيل": "pydbapi.api.redshift.SqlRedshiftCompile",
    "بيدبابي_ابي_ريدشيفت_سقل_ريدشيفت_كومبيل_إنشاء": "pydbapi.api.redshift.SqlRedshiftCompile.create",
    "بيدبابي_ابي_سقليت_سقليت_DB": "pydbapi.api.sqlite.SqliteDB",
    "بيدبابي_ابي_سقليت_سقليت_DB_إنشاء": "pydbapi.api.sqlite.SqliteDB.create",
    "بيدبابي_ابي_سقليت_سقليت_DB_جلب_كون": "pydbapi.api.sqlite.SqliteDB.get_conn",
    "بيدبابي_ابي_سقليت_سقليت_DB_جلب_ينستانك": "pydbapi.api.sqlite.SqliteDB.get_instance",
    "بيدبابي_ابي_سقليت_سقليت_DB_كور_كولومنس": "pydbapi.api.sqlite.SqliteDB.cur_columns",
    "بيدبابي_ابي_سقليت_سقليت_كومبيل": "pydbapi.api.sqlite.SqliteCompile",
    "بيدبابي_ابي_سقليت_سقليت_كومبيل_إنشاء": "pydbapi.api.sqlite.SqliteCompile.create",
    "بيدبابي_ابي_ميسقل_سقل_ميسقل_كومبيل": "pydbapi.api.mysql.SqlMysqlCompile",
    "بيدبابي_ابي_ميسقل_سقل_ميسقل_كومبيل_إنشاء": "pydbapi.api.mysql.SqlMysqlCompile.create",
    "بيدبابي_ابي_ميسقل_سقل_ميسقل_كومبيل_إنشاء_قسّم": "pydbapi.api.mysql.SqlMysqlCompile.create_partition",
    "بيدبابي_ابي_ميسقل_سقل_ميسقل_كومبيل_إنشاء_ينديكسيس": "pydbapi.api.mysql.SqlMysqlCompile.create_indexes",
    "بيدبابي_ابي_ميسقل_سقل_ميسقل_كومبيل_دومبسقل": "pydbapi.api.mysql.SqlMysqlCompile.dumpsql",
    "بيدبابي_ابي_ميسقل_سقل_ميسقل_كومبيل_لودسقل": "pydbapi.api.mysql.SqlMysqlCompile.loadsql",
    "بيدبابي_ابي_ميسقل_ميسقل_DB": "pydbapi.api.mysql.MysqlDB",
    "بيدبابي_ابي_ميسقل_ميسقل_DB_إنشاء": "pydbapi.api.mysql.MysqlDB.create",
    "بيدبابي_ابي_ميسقل_ميسقل_DB_التير_تابليكول": "pydbapi.api.mysql.MysqlDB.alter_tablecol",
    "بيدبابي_ابي_ميسقل_ميسقل_DB_جلب_كون": "pydbapi.api.mysql.MysqlDB.get_conn",
    "بيدبابي_ابي_ميسقل_ميسقل_DB_جلب_ينستانك": "pydbapi.api.mysql.MysqlDB.get_instance",
    "بيدبابي_ابي_ميسقل_ميسقل_DB_دومبداتا": "pydbapi.api.mysql.MysqlDB.dumpdata",
    "بيدبابي_ابي_ميسقل_ميسقل_DB_كور_كولومنس": "pydbapi.api.mysql.MysqlDB.cur_columns",
    "بيدبابي_ابي_ميسقل_ميسقل_DB_لوداتا": "pydbapi.api.mysql.MysqlDB.loaddata",
    "بيدبابي_دب_أساس_DB_ميكسين": "pydbapi.db.base.DBMixin",
    "بيدبابي_دب_أساس_DB_ميكسين_أدرج": "pydbapi.db.base.DBMixin.insert",
    "بيدبابي_دب_أساس_DB_ميكسين_أسقط": "pydbapi.db.base.DBMixin.drop",
    "بيدبابي_دب_أساس_DB_ميكسين_أضف_كولومنس": "pydbapi.db.base.DBMixin.add_columns",
    "بيدبابي_دب_أساس_DB_ميكسين_احذف": "pydbapi.db.base.DBMixin.delete",
    "بيدبابي_دب_أساس_DB_ميكسين_التير_تابليكول_أساس": "pydbapi.db.base.DBMixin.alter_tablecol_base",
    "بيدبابي_دب_أساس_DB_ميكسين_التير_تابلينام": "pydbapi.db.base.DBMixin.alter_tablename",
    "بيدبابي_دب_أساس_DB_ميكسين_التير_كولومن": "pydbapi.db.base.DBMixin.alter_column",
    "بيدبابي_دب_أساس_DB_ميكسين_جلب_كولومنس": "pydbapi.db.base.DBMixin.get_columns",
    "بيدبابي_دب_أساس_DB_ميكسين_سيليكت": "pydbapi.db.base.DBMixin.select",
    "بيدبابي_دب_أساس_D_باس": "pydbapi.db.base.DBbase",
    "بيدبابي_دب_أساس_D_باس_بريبار_سقل_ستاتيمينتس": "pydbapi.db.base.DBbase.prepare_sql_statements",
    "بيدبابي_دب_أساس_D_باس_جلب_كون": "pydbapi.db.base.DBbase.get_conn",
    "بيدبابي_دب_أساس_D_باس_فيتش_كويري_ريسولتس": "pydbapi.db.base.DBbase.fetch_query_results",
    "بيدبابي_دب_أساس_D_باس_كور_ريسولتس": "pydbapi.db.base.DBbase.cur_results",
    "بيدبابي_دب_أساس_D_باس_كور_كولومنس": "pydbapi.db.base.DBbase.cur_columns",
    "بيدبابي_دب_أساس_D_باس_هاندل_بروجريس_تسجيل": "pydbapi.db.base.DBbase.handle_progress_logging",
    "بيدبابي_دب_أساس_D_باس_يكسيكوت": "pydbapi.db.base.DBbase.execute",
    "بيدبابي_دب_فيليكسيك_DB_ملف_يكسيك": "pydbapi.db.fileexec.DBFileExec",
    "بيدبابي_دب_فيليكسيك_DB_ملف_يكسيك_جلب_فيليسقلس": "pydbapi.db.fileexec.DBFileExec.get_filesqls",
    "بيدبابي_دب_فيليكسيك_DB_ملف_يكسيك_ملف_يكسيك": "pydbapi.db.fileexec.DBFileExec.file_exec",
    "بيدبابي_سقل_بارس_سقل_ستاتيمينت": "pydbapi.sql.parse.SqlStatement",
    "بيدبابي_سقل_بارس_سقل_ستاتيمينت_جلب_سوبكويريس": "pydbapi.sql.parse.SqlStatement.get_subqueries",
    "بيدبابي_سقل_بارس_سقل_ستاتيمينت_جلب_ويث_تيستسقل": "pydbapi.sql.parse.SqlStatement.get_with_testsql",
    "بيدبابي_سقل_بارس_سقل_ستاتيمينت_سوبستيتوت_بارامس": "pydbapi.sql.parse.SqlStatement.substitute_params",
    "بيدبابي_سقل_بارس_سقل_ستاتيمينت_فروم_سقلسنيبيتس": "pydbapi.sql.parse.SqlStatement.from_sqlsnippets",
    "بيدبابي_سقل_بارس_سقل_ستاتيمينتس": "pydbapi.sql.parse.SqlStatements",
    "بيدبابي_سقل_بارس_سقل_ستاتيمينتس_سوبستيتوت_بارامس": "pydbapi.sql.parse.SqlStatements.substitute_params",
    "بيدبابي_سقل_بارس_ولد_سقل_بارس": "pydbapi.sql.parse_old.SqlParse",
    "بيدبابي_سقل_بارس_ولد_سقل_بارس_جلب_أول_كومينت": "pydbapi.sql.parse_old.SqlParse.get_first_comment",
    "بيدبابي_سقل_بارس_ولد_سقل_بارس_جلب_تابليس": "pydbapi.sql.parse_old.SqlParse.get_tables",
    "بيدبابي_سقل_بارس_ولد_سقل_بارس_جلب_ستاتيمينت": "pydbapi.sql.parse_old.SqlParse.get_statement",
    "بيدبابي_سقل_بارس_ولد_سقل_بارس_جلب_سوبكويريس": "pydbapi.sql.parse_old.SqlParse.get_subqueries",
    "بيدبابي_سقل_بارس_ولد_سقل_بارس_سوبستيتوت_باراميتيرس": "pydbapi.sql.parse_old.SqlParse.substitute_parameters",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس": "pydbapi.sql.fileparse.SqlFileParse",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس_بارس_ارجومينت": "pydbapi.sql.fileparse.SqlFileParse.parse_argument",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس_بارس_ملف": "pydbapi.sql.fileparse.SqlFileParse.parse_file",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس_جلب_ارجومينتس_ينفيل": "pydbapi.sql.fileparse.SqlFileParse.get_arguments_infile",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس_جلب_سقلس_ينفيل": "pydbapi.sql.fileparse.SqlFileParse.get_sqls_infile",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس_جلب_فيليسقلس": "pydbapi.sql.fileparse.SqlFileParse.get_filesqls",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس_جلب_كونتينت": "pydbapi.sql.fileparse.SqlFileParse.get_content",
    "بيدبابي_سقل_فيليبارس_سقل_ملف_بارس_حدّث_ارجومينتس": "pydbapi.sql.fileparse.SqlFileParse.update_arguments",
    "بيدبابي_سقل_كومبيل_سقل_كومبيل": "pydbapi.sql.compile.SqlCompile",
    "بيدبابي_سقل_كومبيل_سقل_كومبيل_أدرج": "pydbapi.sql.compile.SqlCompile.insert",
    "بيدبابي_سقل_كومبيل_سقل_كومبيل_أسقط": "pydbapi.sql.compile.SqlCompile.drop",
    "بيدبابي_سقل_كومبيل_سقل_كومبيل_أضف_كولومن": "pydbapi.sql.compile.SqlCompile.add_column",
    "بيدبابي_سقل_كومبيل_سقل_كومبيل_إنشاء_نونينديكس": "pydbapi.sql.compile.SqlCompile.create_nonindex",
    "بيدبابي_سقل_كومبيل_سقل_كومبيل_احذف": "pydbapi.sql.compile.SqlCompile.delete",
    "بيدبابي_سقل_كومبيل_سقل_كومبيل_سيليكت_أساس": "pydbapi.sql.compile.SqlCompile.select_base",
    "بيدبابي_كونف_لوجكونف_هل_يبيثون": "pydbapi.conf.logconf.is_ipython",
    "بيدبابي_كونف_ميهاندليرس_ماك_ملف_هاندلير": "pydbapi.conf.myhandlers.MakeFileHandler",
    "بيدبابي_كونف_ميهاندليرس_مكلوجدير": "pydbapi.conf.myhandlers.mklogdir",
    "بيدبابي_موديل_ريسموديل_ريس_موديل": "pydbapi.model.resmodel.ResModel",
    "بيدبابي_موديل_ريسموديل_ريس_موديل_إلى_أدرج_قيم": "pydbapi.model.resmodel.ResModel.to_insert_values",
    "بيدبابي_موديل_ريسموديل_ريس_موديل_إلى_داتافرام": "pydbapi.model.resmodel.ResModel.to_dataframe",
    "بيدبابي_موديل_ريسموديل_ريس_موديل_إلى_كسف": "pydbapi.model.resmodel.ResModel.to_csv",
    "بيدبابي_موديل_ريسموديل_ريس_موديل_فورمات_قيمة": "pydbapi.model.resmodel.ResModel.format_value",
    "بيدبابي_موديل_كولموديل_كولومن_موديل": "pydbapi.model.colmodel.ColumnModel",
    "بيدبابي_موديل_كولموديل_كولومنس_موديل": "pydbapi.model.colmodel.ColumnsModel",
    "بيدبابي_موديل_كولموديل_كولومنس_موديل_ألحق": "pydbapi.model.colmodel.ColumnsModel.append",
    "بيدبابي_موديل_كولموديل_كولومنس_موديل_إلى_قائمة": "pydbapi.model.colmodel.ColumnsModel.to_list",
    "بيدبابي_موديل_كولموديل_كولومنس_موديل_احذف": "pydbapi.model.colmodel.ColumnsModel.remove",
    "بيدبابي_موديل_كولموديل_كولومنس_موديل_التير": "pydbapi.model.colmodel.ColumnsModel.alter",
    "بيدبابي_موديل_كولموديل_كولومنس_موديل_جلب_كولومن_حسب_اسم": "pydbapi.model.colmodel.ColumnsModel.get_column_by_name",
    "بيدبابي_موديل_كولموديل_كولومنس_موديل_مدّد": "pydbapi.model.colmodel.ColumnsModel.extend",
}

PYDBAPI_CONSTS = {
    "بيدبابي_كونف_LOG_BASE_PATH": "pydbapi.conf.LOG_BASE_PATH",
    "بيدبابي_كونف_بروجيكت_NAME": "pydbapi.conf.PROJECT_NAME",
    "بيدبابي_كونف_لوجكونف_LOG_BASE_PATH": "pydbapi.conf.logconf.LOG_BASE_PATH",
    "بيدبابي_كونف_لوجكونف_بروجيكت_NAME": "pydbapi.conf.logconf.PROJECT_NAME",
}

IMPORT_MODULES = ['pydbapi', 'pydbapi.api.mysql', 'pydbapi.api.pydbapimagic', 'pydbapi.api.redshift', 'pydbapi.api.sqlite', 'pydbapi.api.trino', 'pydbapi.conf', 'pydbapi.conf.logconf', 'pydbapi.conf.myhandlers', 'pydbapi.db.base', 'pydbapi.db.fileexec', 'pydbapi.model.colmodel', 'pydbapi.model.resmodel', 'pydbapi.sql.compile', 'pydbapi.sql.fileparse', 'pydbapi.sql.parse', 'pydbapi.sql.parse_old']
IMPORT_CHECK = r"(?<![\w.])(?:pydbapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDBAPI_HELP = [
    "# pydbapi - مكتبة pydbapi للغة APL",
]

_PYDBAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydbapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDBAPI_CONSTS:
        return PYDBAPI_CONSTS[word]
    if word in PYDBAPI_FUNCS:
        return PYDBAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDBAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDBAPI_TOKEN.sub(_pydbapi_replace, text)
