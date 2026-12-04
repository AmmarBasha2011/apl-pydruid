"""مولّد تلقائياً — مكتبة pydruid لـ APL.

مكتبة pydruid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydruid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDRUID_FUNCS = {
    "بيدرويد_اسينك_كلينت_اسينك_بي_درويد": "pydruid.async_client.AsyncPyDruid",
    "بيدرويد_اسينك_كلينت_اسينك_بي_درويد_توبن": "pydruid.async_client.AsyncPyDruid.topn",
    "بيدرويد_اسينك_كلينت_اسينك_بي_درويد_تيميسيريس": "pydruid.async_client.AsyncPyDruid.timeseries",
    "بيدرويد_اسينك_كلينت_اسينك_بي_درويد_جراوبي": "pydruid.async_client.AsyncPyDruid.groupby",
    "بيدرويد_اسينك_كلينت_اسينك_بي_درويد_سيجمينت_ميتاداتا": "pydruid.async_client.AsyncPyDruid.segment_metadata",
    "بيدرويد_اسينك_كلينت_اسينك_بي_درويد_سيليكت": "pydruid.async_client.AsyncPyDruid.select",
    "بيدرويد_اسينك_كلينت_اسينك_بي_درويد_وقت_باونداري": "pydruid.async_client.AsyncPyDruid.time_boundary",
    "بيدرويد_دب_ابي_ابلي_باراميتيرس": "pydruid.db.api.apply_parameters",
    "بيدرويد_دب_ابي_بيرير_اوث": "pydruid.db.api.BearerAuth",
    "بيدرويد_دب_ابي_تشيك_كلوسيد": "pydruid.db.api.check_closed",
    "بيدرويد_دب_ابي_تشيك_نتيجة": "pydruid.db.api.check_result",
    "بيدرويد_دب_ابي_جلب_ديسكريبتيون_فروم_رو": "pydruid.db.api.get_description_from_row",
    "بيدرويد_دب_ابي_جلب_نوع": "pydruid.db.api.get_type",
    "بيدرويد_دب_ابي_روس_فروم_تشونكس": "pydruid.db.api.rows_from_chunks",
    "بيدرويد_دب_ابي_كورسور": "pydruid.db.api.Cursor",
    "بيدرويد_دب_ابي_كورسور_أغلق": "pydruid.db.api.Cursor.close",
    "بيدرويد_دب_ابي_كورسور_التالي": "pydruid.db.api.Cursor.next",
    "بيدرويد_دب_ابي_كورسور_سيتاوتبوتسيزيس": "pydruid.db.api.Cursor.setoutputsizes",
    "بيدرويد_دب_ابي_كورسور_سيتينبوتسيزيس": "pydruid.db.api.Cursor.setinputsizes",
    "بيدرويد_دب_ابي_كورسور_فيتشال": "pydruid.db.api.Cursor.fetchall",
    "بيدرويد_دب_ابي_كورسور_فيتشماني": "pydruid.db.api.Cursor.fetchmany",
    "بيدرويد_دب_ابي_كورسور_فيتشون": "pydruid.db.api.Cursor.fetchone",
    "بيدرويد_دب_ابي_كورسور_يكسيكوت": "pydruid.db.api.Cursor.execute",
    "بيدرويد_دب_ابي_كورسور_يكسيكوتيماني": "pydruid.db.api.Cursor.executemany",
    "بيدرويد_دب_ابي_كونيكت": "pydruid.db.api.connect",
    "بيدرويد_دب_ابي_كونيكتيون": "pydruid.db.api.Connection",
    "بيدرويد_دب_ابي_كونيكتيون_أغلق": "pydruid.db.api.Connection.close",
    "بيدرويد_دب_ابي_كونيكتيون_كورسور": "pydruid.db.api.Connection.cursor",
    "بيدرويد_دب_ابي_كونيكتيون_كوميت": "pydruid.db.api.Connection.commit",
    "بيدرويد_دب_ابي_كونيكتيون_يكسيكوت": "pydruid.db.api.Connection.execute",
    "بيدرويد_دب_ابي_نوع": "pydruid.db.api.Type",
    "بيدرويد_دب_ابي_يسكاب": "pydruid.db.api.escape",
    "بيدرويد_دب_سقلالتشيمي_جلب_افتراضي": "pydruid.db.sqlalchemy.get_default",
    "بيدرويد_دب_سقلالتشيمي_جلب_هل_نولابل": "pydruid.db.sqlalchemy.get_is_nullable",
    "بيدرويد_دب_سقلالتشيمي_درويد_HTTPS_دياليكت": "pydruid.db.sqlalchemy.DruidHTTPSDialect",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت": "pydruid.db.sqlalchemy.DruidDialect",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_إنشاء_كونيكت_ارجس": "pydruid.db.sqlalchemy.DruidDialect.create_connect_args",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_بك_كونسترينت": "pydruid.db.sqlalchemy.DruidDialect.get_pk_constraint",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تابل_خيارات": "pydruid.db.sqlalchemy.DruidDialect.get_table_options",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تابل_كومينت": "pydruid.db.sqlalchemy.DruidDialect.get_table_comment",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تابل_ناميس": "pydruid.db.sqlalchemy.DruidDialect.get_table_names",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تشيك_كونسترينتس": "pydruid.db.sqlalchemy.DruidDialect.get_check_constraints",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_ستشيما_ناميس": "pydruid.db.sqlalchemy.DruidDialect.get_schema_names",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_عرض_ديفينيتيون": "pydruid.db.sqlalchemy.DruidDialect.get_view_definition",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_عرض_ناميس": "pydruid.db.sqlalchemy.DruidDialect.get_view_names",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_فريد_كونسترينتس": "pydruid.db.sqlalchemy.DruidDialect.get_unique_constraints",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_فوريجن_مفاتيح": "pydruid.db.sqlalchemy.DruidDialect.get_foreign_keys",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_كولومنس": "pydruid.db.sqlalchemy.DruidDialect.get_columns",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_ينديكسيس": "pydruid.db.sqlalchemy.DruidDialect.get_indexes",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_دبابي": "pydruid.db.sqlalchemy.DruidDialect.dbapi",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_دو_بينج": "pydruid.db.sqlalchemy.DruidDialect.do_ping",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_دو_رولباك": "pydruid.db.sqlalchemy.DruidDialect.do_rollback",
    "بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_يملك_تابل": "pydruid.db.sqlalchemy.DruidDialect.has_table",
    "بيدرويد_دب_سقلالتشيمي_درويد_كومبيلير": "pydruid.db.sqlalchemy.DruidCompiler",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير": "pydruid.db.sqlalchemy.DruidTypeCompiler",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_BLOB": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BLOB",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_CHAR": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_CHAR",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_CLOB": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_CLOB",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_DATE": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_DATE",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_NCHAR": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NCHAR",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_NCLOB": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NCLOB",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_REAL": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_REAL",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_TEXT": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_TEXT",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_TIME": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_TIME",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_بولين": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BOOLEAN",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_بيجينت": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BIGINT",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_بيناري": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BINARY",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_تاريخ_ووقت": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_DATETIME",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_تيميستامب": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_TIMESTAMP",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_ديسيمال": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_DECIMAL",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_سمالينت": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_SMALLINT",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_فاربيناري": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_VARBINARY",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_فارتشار": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_VARCHAR",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_نفارتشار": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NVARCHAR",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_نوميريك": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NUMERIC",
    "بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_ينتيجير": "pydruid.db.sqlalchemy.DruidTypeCompiler.visit_INTEGER",
    "بيدرويد_دب_سقلالتشيمي_درويد_يدينتيفير_بريبارير": "pydruid.db.sqlalchemy.DruidIdentifierPreparer",
    "بيدرويد_دب_سقلالتشيمي_ونيفيرسال_ضبط": "pydruid.db.sqlalchemy.UniversalSet",
    "بيدرويد_دب_يكسيبتيونس_بروجرامينج_خطأ": "pydruid.db.exceptions.ProgrammingError",
    "بيدرويد_دب_يكسيبتيونس_بيانات_خطأ": "pydruid.db.exceptions.DataError",
    "بيدرويد_دب_يكسيبتيونس_خطأ": "pydruid.db.exceptions.Error",
    "بيدرويد_دب_يكسيبتيونس_داتاباس_خطأ": "pydruid.db.exceptions.DatabaseError",
    "بيدرويد_دب_يكسيبتيونس_كومبيل_خطأ": "pydruid.db.exceptions.CompileError",
    "بيدرويد_دب_يكسيبتيونس_نوت_سوبورتيد_خطأ": "pydruid.db.exceptions.NotSupportedError",
    "بيدرويد_دب_يكسيبتيونس_وارنينج": "pydruid.db.exceptions.Warning",
    "بيدرويد_دب_يكسيبتيونس_وبيراتيونال_خطأ": "pydruid.db.exceptions.OperationalError",
    "بيدرويد_دب_يكسيبتيونس_ينتيجريتي_خطأ": "pydruid.db.exceptions.IntegrityError",
    "بيدرويد_دب_يكسيبتيونس_ينتيرفاك_خطأ": "pydruid.db.exceptions.InterfaceError",
    "بيدرويد_دب_يكسيبتيونس_ينتيرنال_خطأ": "pydruid.db.exceptions.InternalError",
    "بيدرويد_كلينت_أساس_درويد_كلينت": "pydruid.client.BaseDruidClient",
    "بيدرويد_كلينت_أساس_درويد_كلينت_توبن": "pydruid.client.BaseDruidClient.topn",
    "بيدرويد_كلينت_أساس_درويد_كلينت_تيميسيريس": "pydruid.client.BaseDruidClient.timeseries",
    "بيدرويد_كلينت_أساس_درويد_كلينت_جراوبي": "pydruid.client.BaseDruidClient.groupby",
    "بيدرويد_كلينت_أساس_درويد_كلينت_سوب_كويري": "pydruid.client.BaseDruidClient.sub_query",
    "بيدرويد_كلينت_أساس_درويد_كلينت_سيجمينت_ميتاداتا": "pydruid.client.BaseDruidClient.segment_metadata",
    "بيدرويد_كلينت_أساس_درويد_كلينت_سيليكت": "pydruid.client.BaseDruidClient.select",
    "بيدرويد_كلينت_أساس_درويد_كلينت_ضبط_باسيك_اوث_كريدينتيالس": "pydruid.client.BaseDruidClient.set_basic_auth_credentials",
    "بيدرويد_كلينت_أساس_درويد_كلينت_ضبط_بروكسيس": "pydruid.client.BaseDruidClient.set_proxies",
    "بيدرويد_كلينت_أساس_درويد_كلينت_وقت_باونداري": "pydruid.client.BaseDruidClient.time_boundary",
    "بيدرويد_كلينت_أساس_درويد_كلينت_يكسبورت_بانداس": "pydruid.client.BaseDruidClient.export_pandas",
    "بيدرويد_كلينت_أساس_درويد_كلينت_يكسبورت_تسف": "pydruid.client.BaseDruidClient.export_tsv",
    "بيدرويد_كلينت_بي_درويد": "pydruid.client.PyDruid",
    "بيدرويد_كلينت_بي_درويد_سكان": "pydruid.client.PyDruid.scan",
    "بيدرويد_كونسول_جلب_اوتوكومبليت": "pydruid.console.get_autocomplete",
    "بيدرويد_كونسول_جلب_تابليس": "pydruid.console.get_tables",
    "بيدرويد_كونسول_جلب_كونيكتيون_كوارجس": "pydruid.console.get_connection_kwargs",
    "بيدرويد_كونسول_دوكومينت_ستيل": "pydruid.console.DocumentStyle",
    "بيدرويد_كونسول_مين": "pydruid.console.main",
    "بيدرويد_كويري_كويري": "pydruid.query.Query",
    "بيدرويد_كويري_كويري_أدرج": "pydruid.query.Query.insert",
    "بيدرويد_كويري_كويري_بارس": "pydruid.query.Query.parse",
    "بيدرويد_كويري_كويري_بويلدير": "pydruid.query.QueryBuilder",
    "بيدرويد_كويري_كويري_بويلدير_بارس_داتاساورك": "pydruid.query.QueryBuilder.parse_datasource",
    "بيدرويد_كويري_كويري_بويلدير_بويلد_كويري": "pydruid.query.QueryBuilder.build_query",
    "بيدرويد_كويري_كويري_بويلدير_توبن": "pydruid.query.QueryBuilder.topn",
    "بيدرويد_كويري_كويري_بويلدير_تيميسيريس": "pydruid.query.QueryBuilder.timeseries",
    "بيدرويد_كويري_كويري_بويلدير_جراوبي": "pydruid.query.QueryBuilder.groupby",
    "بيدرويد_كويري_كويري_بويلدير_سكان": "pydruid.query.QueryBuilder.scan",
    "بيدرويد_كويري_كويري_بويلدير_سوبكويري": "pydruid.query.QueryBuilder.subquery",
    "بيدرويد_كويري_كويري_بويلدير_سيجمينت_ميتاداتا": "pydruid.query.QueryBuilder.segment_metadata",
    "بيدرويد_كويري_كويري_بويلدير_سيرتش": "pydruid.query.QueryBuilder.search",
    "بيدرويد_كويري_كويري_بويلدير_سيليكت": "pydruid.query.QueryBuilder.select",
    "بيدرويد_كويري_كويري_بويلدير_فاليدات_كويري": "pydruid.query.QueryBuilder.validate_query",
    "بيدرويد_كويري_كويري_بويلدير_وقت_باونداري": "pydruid.query.QueryBuilder.time_boundary",
    "بيدرويد_كويري_كويري_يكسبورت_بانداس": "pydruid.query.Query.export_pandas",
    "بيدرويد_كويري_كويري_يكسبورت_تسف": "pydruid.query.Query.export_tsv",
    "بيدرويد_وتيلس_اجريجاتورس_أدنى": "pydruid.utils.aggregators.min",
    "بيدرويد_وتيلس_اجريجاتورس_أقصى": "pydruid.utils.aggregators.max",
    "بيدرويد_وتيلس_اجريجاتورس_بويلد_اجريجاتورس": "pydruid.utils.aggregators.build_aggregators",
    "بيدرويد_وتيلس_اجريجاتورس_ثيتاسكيتش": "pydruid.utils.aggregators.thetasketch",
    "بيدرويد_وتيلس_اجريجاتورس_جافاسكريبت": "pydruid.utils.aggregators.javascript",
    "بيدرويد_وتيلس_اجريجاتورس_داوبليسوم": "pydruid.utils.aggregators.doublesum",
    "بيدرويد_وتيلس_اجريجاتورس_داوبليماكس": "pydruid.utils.aggregators.doublemax",
    "بيدرويد_وتيلس_اجريجاتورس_داوبليمين": "pydruid.utils.aggregators.doublemin",
    "بيدرويد_وتيلس_اجريجاتورس_سترينجفيرست": "pydruid.utils.aggregators.stringfirst",
    "بيدرويد_وتيلس_اجريجاتورس_سترينجلاست": "pydruid.utils.aggregators.stringlast",
    "بيدرويد_وتيلس_اجريجاتورس_عدد": "pydruid.utils.aggregators.count",
    "بيدرويد_وتيلس_اجريجاتورس_فيلتيريد": "pydruid.utils.aggregators.filtered",
    "بيدرويد_وتيلس_اجريجاتورس_كارديناليتي": "pydruid.utils.aggregators.cardinality",
    "بيدرويد_وتيلس_اجريجاتورس_كوانتيليس_داوبليس_سكيتش": "pydruid.utils.aggregators.quantilesDoublesSketch",
    "بيدرويد_وتيلس_اجريجاتورس_لونجسوم": "pydruid.utils.aggregators.longsum",
    "بيدرويد_وتيلس_اجريجاتورس_لونجماكس": "pydruid.utils.aggregators.longmax",
    "بيدرويد_وتيلس_اجريجاتورس_لونجمين": "pydruid.utils.aggregators.longmin",
    "بيدرويد_وتيلس_اجريجاتورس_هيبيرونيكوي": "pydruid.utils.aggregators.hyperunique",
    "بيدرويد_وتيلس_بوستاجريجاتور_بوستاجريجاتور": "pydruid.utils.postaggregator.Postaggregator",
    "بيدرويد_وتيلس_بوستاجريجاتور_بوستاجريجاتور_بويلد_بوست_اجريجاتورس": "pydruid.utils.postaggregator.Postaggregator.build_post_aggregators",
    "بيدرويد_وتيلس_بوستاجريجاتور_بوستاجريجاتور_فيلدس": "pydruid.utils.postaggregator.Postaggregator.fields",
    "بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش": "pydruid.utils.postaggregator.ThetaSketch",
    "بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_وب": "pydruid.utils.postaggregator.ThetaSketchOp",
    "بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_وب_بويلد_بوست_اجريجاتورس": "pydruid.utils.postaggregator.ThetaSketchOp.build_post_aggregators",
    "بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_وب_فيلدس": "pydruid.utils.postaggregator.ThetaSketchOp.fields",
    "بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_يستيمات": "pydruid.utils.postaggregator.ThetaSketchEstimate",
    "بيدرويد_وتيلس_بوستاجريجاتور_داوبل_جريتيست": "pydruid.utils.postaggregator.DoubleGreatest",
    "بيدرويد_وتيلس_بوستاجريجاتور_داوبل_ليست": "pydruid.utils.postaggregator.DoubleLeast",
    "بيدرويد_وتيلس_بوستاجريجاتور_فيلد": "pydruid.utils.postaggregator.Field",
    "بيدرويد_وتيلس_بوستاجريجاتور_كوانتيل": "pydruid.utils.postaggregator.Quantile",
    "بيدرويد_وتيلس_بوستاجريجاتور_كوانتيليس": "pydruid.utils.postaggregator.Quantiles",
    "بيدرويد_وتيلس_بوستاجريجاتور_كوانتيليس_داوبليس_سكيتش_إلى_كوانتيل": "pydruid.utils.postaggregator.QuantilesDoublesSketchToQuantile",
    "بيدرويد_وتيلس_بوستاجريجاتور_كونست": "pydruid.utils.postaggregator.Const",
    "بيدرويد_وتيلس_بوستاجريجاتور_لونج_جريتيست": "pydruid.utils.postaggregator.LongGreatest",
    "بيدرويد_وتيلس_بوستاجريجاتور_لونج_ليست": "pydruid.utils.postaggregator.LongLeast",
    "بيدرويد_وتيلس_بوستاجريجاتور_هيبير_فريد_كارديناليتي": "pydruid.utils.postaggregator.HyperUniqueCardinality",
    "بيدرويد_وتيلس_ديمينسيونس_أساس_ريجيكس_يكستراكتيون": "pydruid.utils.dimensions.BaseRegexExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_أساس_ريجيكس_يكستراكتيون_بويلد": "pydruid.utils.dimensions.BaseRegexExtraction.build",
    "بيدرويد_وتيلس_ديمينسيونس_بارتيال_يكستراكتيون": "pydruid.utils.dimensions.PartialExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_بويلد_ديمينسيون": "pydruid.utils.dimensions.build_dimension",
    "بيدرويد_وتيلس_ديمينسيونس_جافاسكريبت_يكستراكتيون": "pydruid.utils.dimensions.JavascriptExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_جافاسكريبت_يكستراكتيون_بويلد": "pydruid.utils.dimensions.JavascriptExtraction.build",
    "بيدرويد_وتيلس_ديمينسيونس_ديمينسيون_سبيك": "pydruid.utils.dimensions.DimensionSpec",
    "بيدرويد_وتيلس_ديمينسيونس_ديمينسيون_سبيك_بويلد": "pydruid.utils.dimensions.DimensionSpec.build",
    "بيدرويد_وتيلس_ديمينسيونس_ريجيستيريد_لوكوب_يكستراكتيون": "pydruid.utils.dimensions.RegisteredLookupExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_ريجيستيريد_لوكوب_يكستراكتيون_بويلد_لوكوب": "pydruid.utils.dimensions.RegisteredLookupExtraction.build_lookup",
    "بيدرويد_وتيلس_ديمينسيونس_ريجيكس_فيلتيريد_سبيك": "pydruid.utils.dimensions.RegexFilteredSpec",
    "بيدرويد_وتيلس_ديمينسيونس_ريجيكس_فيلتيريد_سبيك_بويلد": "pydruid.utils.dimensions.RegexFilteredSpec.build",
    "بيدرويد_وتيلس_ديمينسيونس_ريجيكس_يكستراكتيون": "pydruid.utils.dimensions.RegexExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_طبّق_لوكوب_يكستراكتيون": "pydruid.utils.dimensions.MapLookupExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_طبّق_لوكوب_يكستراكتيون_بويلد_لوكوب": "pydruid.utils.dimensions.MapLookupExtraction.build_lookup",
    "بيدرويد_وتيلس_ديمينسيونس_فيلتيريد_سبيك": "pydruid.utils.dimensions.FilteredSpec",
    "بيدرويد_وتيلس_ديمينسيونس_فيلتيريد_سبيك_بويلد": "pydruid.utils.dimensions.FilteredSpec.build",
    "بيدرويد_وتيلس_ديمينسيونس_قائمة_فيلتيريد_سبيك": "pydruid.utils.dimensions.ListFilteredSpec",
    "بيدرويد_وتيلس_ديمينسيونس_قائمة_فيلتيريد_سبيك_بويلد": "pydruid.utils.dimensions.ListFilteredSpec.build",
    "بيدرويد_وتيلس_ديمينسيونس_لوكوب_يكستراكتيون": "pydruid.utils.dimensions.LookupExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_لوكوب_يكستراكتيون_بويلد": "pydruid.utils.dimensions.LookupExtraction.build",
    "بيدرويد_وتيلس_ديمينسيونس_لوكوب_يكستراكتيون_بويلد_لوكوب": "pydruid.utils.dimensions.LookupExtraction.build_lookup",
    "بيدرويد_وتيلس_ديمينسيونس_ناميسباك_لوكوب_يكستراكتيون": "pydruid.utils.dimensions.NamespaceLookupExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_ناميسباك_لوكوب_يكستراكتيون_بويلد_لوكوب": "pydruid.utils.dimensions.NamespaceLookupExtraction.build_lookup",
    "بيدرويد_وتيلس_ديمينسيونس_وقت_فورمات_يكستراكتيون": "pydruid.utils.dimensions.TimeFormatExtraction",
    "بيدرويد_وتيلس_ديمينسيونس_وقت_فورمات_يكستراكتيون_بويلد": "pydruid.utils.dimensions.TimeFormatExtraction.build",
    "بيدرويد_وتيلس_ديمينسيونس_يكستراكتيون_فونكتيون": "pydruid.utils.dimensions.ExtractionFunction",
    "بيدرويد_وتيلس_ديمينسيونس_يكستراكتيون_فونكتيون_بويلد": "pydruid.utils.dimensions.ExtractionFunction.build",
    "بيدرويد_وتيلس_فيلتيرس_باوند": "pydruid.utils.filters.Bound",
    "بيدرويد_وتيلس_فيلتيرس_جافا_سكريبت": "pydruid.utils.filters.JavaScript",
    "بيدرويد_وتيلس_فيلتيرس_ديمينسيون": "pydruid.utils.filters.Dimension",
    "بيدرويد_وتيلس_فيلتيرس_سباتيال": "pydruid.utils.filters.Spatial",
    "بيدرويد_وتيلس_فيلتيرس_صفّي": "pydruid.utils.filters.Filter",
    "بيدرويد_وتيلس_فيلتيرس_صفّي_بويلد_صفّي": "pydruid.utils.filters.Filter.build_filter",
    "بيدرويد_وتيلس_فيلتيرس_صفّي_شو": "pydruid.utils.filters.Filter.show",
    "بيدرويد_وتيلس_فيلتيرس_ينتيرفال": "pydruid.utils.filters.Interval",
    "بيدرويد_وتيلس_كويري_وتيلس_ونيكود_وريتير": "pydruid.utils.query_utils.UnicodeWriter",
    "بيدرويد_وتيلس_كويري_وتيلس_ونيكود_وريتير_وريتيرو": "pydruid.utils.query_utils.UnicodeWriter.writerow",
    "بيدرويد_وتيلس_كويري_وتيلس_ونيكود_وريتير_وريتيروس": "pydruid.utils.query_utils.UnicodeWriter.writerows",
    "بيدرويد_وتيلس_هافينج_اجريجاتيون": "pydruid.utils.having.Aggregation",
    "بيدرويد_وتيلس_هافينج_ديمينسيون": "pydruid.utils.having.Dimension",
    "بيدرويد_وتيلس_هافينج_هافينج": "pydruid.utils.having.Having",
    "بيدرويد_وتيلس_هافينج_هافينج_بويلد_هافينج": "pydruid.utils.having.Having.build_having",
    "بيدرويد_وتيلس_هافينج_هافينج_شو": "pydruid.utils.having.Having.show",
}

PYDRUID_CONSTS = {
    "بيدرويد_دب_ابي_نوع_بولين": "pydruid.db.api.Type.BOOLEAN",
    "بيدرويد_دب_ابي_نوع_رقم": "pydruid.db.api.Type.NUMBER",
    "بيدرويد_دب_ابي_نوع_نص": "pydruid.db.api.Type.STRING",
}

IMPORT_MODULES = ['pydruid', 'pydruid.async_client', 'pydruid.client', 'pydruid.console', 'pydruid.db.api', 'pydruid.db.exceptions', 'pydruid.db.sqlalchemy', 'pydruid.query', 'pydruid.utils.aggregators', 'pydruid.utils.dimensions', 'pydruid.utils.filters', 'pydruid.utils.having', 'pydruid.utils.postaggregator', 'pydruid.utils.query_utils']
IMPORT_CHECK = r"(?<![\w.])(?:pydruid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDRUID_HELP = [
    "# pydruid - مكتبة pydruid للغة APL",
]

_PYDRUID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydruid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDRUID_CONSTS:
        return PYDRUID_CONSTS[word]
    if word in PYDRUID_FUNCS:
        return PYDRUID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDRUID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDRUID_TOKEN.sub(_pydruid_replace, text)
