# مكتبة pydruid للغة APL

مكتبة pydruid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydruid`.

## التثبيت

```
عمار مكتبة تحميل pydruid
```

أو من داخل مشروعك:

```apl
استورد pydruid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydruid`، فلازم تكون متسطبة:

```
pip install pydruid
```

## الكلمات اللي بتضيفها

**209 عنصراً عربياً** (الدوال: 206، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدرويد_اسينك_كلينت_اسينك_بي_درويد` | `pydruid.async_client.AsyncPyDruid` | دالة |
| `بيدرويد_اسينك_كلينت_اسينك_بي_درويد_توبن` | `pydruid.async_client.AsyncPyDruid.topn` | دالة |
| `بيدرويد_اسينك_كلينت_اسينك_بي_درويد_تيميسيريس` | `pydruid.async_client.AsyncPyDruid.timeseries` | دالة |
| `بيدرويد_اسينك_كلينت_اسينك_بي_درويد_جراوبي` | `pydruid.async_client.AsyncPyDruid.groupby` | دالة |
| `بيدرويد_اسينك_كلينت_اسينك_بي_درويد_سيجمينت_ميتاداتا` | `pydruid.async_client.AsyncPyDruid.segment_metadata` | دالة |
| `بيدرويد_اسينك_كلينت_اسينك_بي_درويد_سيليكت` | `pydruid.async_client.AsyncPyDruid.select` | دالة |
| `بيدرويد_اسينك_كلينت_اسينك_بي_درويد_وقت_باونداري` | `pydruid.async_client.AsyncPyDruid.time_boundary` | دالة |
| `بيدرويد_دب_ابي_ابلي_باراميتيرس` | `pydruid.db.api.apply_parameters` | دالة |
| `بيدرويد_دب_ابي_بيرير_اوث` | `pydruid.db.api.BearerAuth` | دالة |
| `بيدرويد_دب_ابي_تشيك_كلوسيد` | `pydruid.db.api.check_closed` | دالة |
| `بيدرويد_دب_ابي_تشيك_نتيجة` | `pydruid.db.api.check_result` | دالة |
| `بيدرويد_دب_ابي_جلب_ديسكريبتيون_فروم_رو` | `pydruid.db.api.get_description_from_row` | دالة |
| `بيدرويد_دب_ابي_جلب_نوع` | `pydruid.db.api.get_type` | دالة |
| `بيدرويد_دب_ابي_روس_فروم_تشونكس` | `pydruid.db.api.rows_from_chunks` | دالة |
| `بيدرويد_دب_ابي_كورسور` | `pydruid.db.api.Cursor` | دالة |
| `بيدرويد_دب_ابي_كورسور_أغلق` | `pydruid.db.api.Cursor.close` | دالة |
| `بيدرويد_دب_ابي_كورسور_التالي` | `pydruid.db.api.Cursor.next` | دالة |
| `بيدرويد_دب_ابي_كورسور_سيتاوتبوتسيزيس` | `pydruid.db.api.Cursor.setoutputsizes` | دالة |
| `بيدرويد_دب_ابي_كورسور_سيتينبوتسيزيس` | `pydruid.db.api.Cursor.setinputsizes` | دالة |
| `بيدرويد_دب_ابي_كورسور_فيتشال` | `pydruid.db.api.Cursor.fetchall` | دالة |
| `بيدرويد_دب_ابي_كورسور_فيتشماني` | `pydruid.db.api.Cursor.fetchmany` | دالة |
| `بيدرويد_دب_ابي_كورسور_فيتشون` | `pydruid.db.api.Cursor.fetchone` | دالة |
| `بيدرويد_دب_ابي_كورسور_يكسيكوت` | `pydruid.db.api.Cursor.execute` | دالة |
| `بيدرويد_دب_ابي_كورسور_يكسيكوتيماني` | `pydruid.db.api.Cursor.executemany` | دالة |
| `بيدرويد_دب_ابي_كونيكت` | `pydruid.db.api.connect` | دالة |
| `بيدرويد_دب_ابي_كونيكتيون` | `pydruid.db.api.Connection` | دالة |
| `بيدرويد_دب_ابي_كونيكتيون_أغلق` | `pydruid.db.api.Connection.close` | دالة |
| `بيدرويد_دب_ابي_كونيكتيون_كورسور` | `pydruid.db.api.Connection.cursor` | دالة |
| `بيدرويد_دب_ابي_كونيكتيون_كوميت` | `pydruid.db.api.Connection.commit` | دالة |
| `بيدرويد_دب_ابي_كونيكتيون_يكسيكوت` | `pydruid.db.api.Connection.execute` | دالة |
| `بيدرويد_دب_ابي_نوع` | `pydruid.db.api.Type` | دالة |
| `بيدرويد_دب_ابي_يسكاب` | `pydruid.db.api.escape` | دالة |
| `بيدرويد_دب_سقلالتشيمي_جلب_افتراضي` | `pydruid.db.sqlalchemy.get_default` | دالة |
| `بيدرويد_دب_سقلالتشيمي_جلب_هل_نولابل` | `pydruid.db.sqlalchemy.get_is_nullable` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_HTTPS_دياليكت` | `pydruid.db.sqlalchemy.DruidHTTPSDialect` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت` | `pydruid.db.sqlalchemy.DruidDialect` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_إنشاء_كونيكت_ارجس` | `pydruid.db.sqlalchemy.DruidDialect.create_connect_args` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_بك_كونسترينت` | `pydruid.db.sqlalchemy.DruidDialect.get_pk_constraint` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تابل_خيارات` | `pydruid.db.sqlalchemy.DruidDialect.get_table_options` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تابل_كومينت` | `pydruid.db.sqlalchemy.DruidDialect.get_table_comment` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تابل_ناميس` | `pydruid.db.sqlalchemy.DruidDialect.get_table_names` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_تشيك_كونسترينتس` | `pydruid.db.sqlalchemy.DruidDialect.get_check_constraints` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_ستشيما_ناميس` | `pydruid.db.sqlalchemy.DruidDialect.get_schema_names` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_عرض_ديفينيتيون` | `pydruid.db.sqlalchemy.DruidDialect.get_view_definition` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_عرض_ناميس` | `pydruid.db.sqlalchemy.DruidDialect.get_view_names` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_فريد_كونسترينتس` | `pydruid.db.sqlalchemy.DruidDialect.get_unique_constraints` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_فوريجن_مفاتيح` | `pydruid.db.sqlalchemy.DruidDialect.get_foreign_keys` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_كولومنس` | `pydruid.db.sqlalchemy.DruidDialect.get_columns` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_جلب_ينديكسيس` | `pydruid.db.sqlalchemy.DruidDialect.get_indexes` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_دبابي` | `pydruid.db.sqlalchemy.DruidDialect.dbapi` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_دو_بينج` | `pydruid.db.sqlalchemy.DruidDialect.do_ping` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_دو_رولباك` | `pydruid.db.sqlalchemy.DruidDialect.do_rollback` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_دياليكت_يملك_تابل` | `pydruid.db.sqlalchemy.DruidDialect.has_table` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_كومبيلير` | `pydruid.db.sqlalchemy.DruidCompiler` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير` | `pydruid.db.sqlalchemy.DruidTypeCompiler` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_BLOB` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BLOB` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_CHAR` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_CHAR` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_CLOB` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_CLOB` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_DATE` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_DATE` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_NCHAR` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NCHAR` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_NCLOB` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NCLOB` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_REAL` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_REAL` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_TEXT` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_TEXT` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_TIME` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_TIME` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_بولين` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BOOLEAN` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_بيجينت` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BIGINT` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_بيناري` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_BINARY` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_تاريخ_ووقت` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_DATETIME` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_تيميستامب` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_TIMESTAMP` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_ديسيمال` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_DECIMAL` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_سمالينت` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_SMALLINT` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_فاربيناري` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_VARBINARY` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_فارتشار` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_VARCHAR` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_نفارتشار` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NVARCHAR` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_نوميريك` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_NUMERIC` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_نوع_كومبيلير_فيسيت_ينتيجير` | `pydruid.db.sqlalchemy.DruidTypeCompiler.visit_INTEGER` | دالة |
| `بيدرويد_دب_سقلالتشيمي_درويد_يدينتيفير_بريبارير` | `pydruid.db.sqlalchemy.DruidIdentifierPreparer` | دالة |
| `بيدرويد_دب_سقلالتشيمي_ونيفيرسال_ضبط` | `pydruid.db.sqlalchemy.UniversalSet` | دالة |
| `بيدرويد_دب_يكسيبتيونس_بروجرامينج_خطأ` | `pydruid.db.exceptions.ProgrammingError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_بيانات_خطأ` | `pydruid.db.exceptions.DataError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_خطأ` | `pydruid.db.exceptions.Error` | دالة |
| `بيدرويد_دب_يكسيبتيونس_داتاباس_خطأ` | `pydruid.db.exceptions.DatabaseError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_كومبيل_خطأ` | `pydruid.db.exceptions.CompileError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_نوت_سوبورتيد_خطأ` | `pydruid.db.exceptions.NotSupportedError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_وارنينج` | `pydruid.db.exceptions.Warning` | دالة |
| `بيدرويد_دب_يكسيبتيونس_وبيراتيونال_خطأ` | `pydruid.db.exceptions.OperationalError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_ينتيجريتي_خطأ` | `pydruid.db.exceptions.IntegrityError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_ينتيرفاك_خطأ` | `pydruid.db.exceptions.InterfaceError` | دالة |
| `بيدرويد_دب_يكسيبتيونس_ينتيرنال_خطأ` | `pydruid.db.exceptions.InternalError` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت` | `pydruid.client.BaseDruidClient` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_توبن` | `pydruid.client.BaseDruidClient.topn` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_تيميسيريس` | `pydruid.client.BaseDruidClient.timeseries` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_جراوبي` | `pydruid.client.BaseDruidClient.groupby` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_سوب_كويري` | `pydruid.client.BaseDruidClient.sub_query` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_سيجمينت_ميتاداتا` | `pydruid.client.BaseDruidClient.segment_metadata` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_سيليكت` | `pydruid.client.BaseDruidClient.select` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_ضبط_باسيك_اوث_كريدينتيالس` | `pydruid.client.BaseDruidClient.set_basic_auth_credentials` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_ضبط_بروكسيس` | `pydruid.client.BaseDruidClient.set_proxies` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_وقت_باونداري` | `pydruid.client.BaseDruidClient.time_boundary` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_يكسبورت_بانداس` | `pydruid.client.BaseDruidClient.export_pandas` | دالة |
| `بيدرويد_كلينت_أساس_درويد_كلينت_يكسبورت_تسف` | `pydruid.client.BaseDruidClient.export_tsv` | دالة |
| `بيدرويد_كلينت_بي_درويد` | `pydruid.client.PyDruid` | دالة |
| `بيدرويد_كلينت_بي_درويد_سكان` | `pydruid.client.PyDruid.scan` | دالة |
| `بيدرويد_كونسول_جلب_اوتوكومبليت` | `pydruid.console.get_autocomplete` | دالة |
| `بيدرويد_كونسول_جلب_تابليس` | `pydruid.console.get_tables` | دالة |
| `بيدرويد_كونسول_جلب_كونيكتيون_كوارجس` | `pydruid.console.get_connection_kwargs` | دالة |
| `بيدرويد_كونسول_دوكومينت_ستيل` | `pydruid.console.DocumentStyle` | دالة |
| `بيدرويد_كونسول_مين` | `pydruid.console.main` | دالة |
| `بيدرويد_كويري_كويري` | `pydruid.query.Query` | دالة |
| `بيدرويد_كويري_كويري_أدرج` | `pydruid.query.Query.insert` | دالة |
| `بيدرويد_كويري_كويري_بارس` | `pydruid.query.Query.parse` | دالة |
| `بيدرويد_كويري_كويري_بويلدير` | `pydruid.query.QueryBuilder` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_بارس_داتاساورك` | `pydruid.query.QueryBuilder.parse_datasource` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_بويلد_كويري` | `pydruid.query.QueryBuilder.build_query` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_توبن` | `pydruid.query.QueryBuilder.topn` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_تيميسيريس` | `pydruid.query.QueryBuilder.timeseries` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_جراوبي` | `pydruid.query.QueryBuilder.groupby` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_سكان` | `pydruid.query.QueryBuilder.scan` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_سوبكويري` | `pydruid.query.QueryBuilder.subquery` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_سيجمينت_ميتاداتا` | `pydruid.query.QueryBuilder.segment_metadata` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_سيرتش` | `pydruid.query.QueryBuilder.search` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_سيليكت` | `pydruid.query.QueryBuilder.select` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_فاليدات_كويري` | `pydruid.query.QueryBuilder.validate_query` | دالة |
| `بيدرويد_كويري_كويري_بويلدير_وقت_باونداري` | `pydruid.query.QueryBuilder.time_boundary` | دالة |
| `بيدرويد_كويري_كويري_يكسبورت_بانداس` | `pydruid.query.Query.export_pandas` | دالة |
| `بيدرويد_كويري_كويري_يكسبورت_تسف` | `pydruid.query.Query.export_tsv` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_أدنى` | `pydruid.utils.aggregators.min` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_أقصى` | `pydruid.utils.aggregators.max` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_بويلد_اجريجاتورس` | `pydruid.utils.aggregators.build_aggregators` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_ثيتاسكيتش` | `pydruid.utils.aggregators.thetasketch` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_جافاسكريبت` | `pydruid.utils.aggregators.javascript` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_داوبليسوم` | `pydruid.utils.aggregators.doublesum` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_داوبليماكس` | `pydruid.utils.aggregators.doublemax` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_داوبليمين` | `pydruid.utils.aggregators.doublemin` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_سترينجفيرست` | `pydruid.utils.aggregators.stringfirst` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_سترينجلاست` | `pydruid.utils.aggregators.stringlast` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_عدد` | `pydruid.utils.aggregators.count` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_فيلتيريد` | `pydruid.utils.aggregators.filtered` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_كارديناليتي` | `pydruid.utils.aggregators.cardinality` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_كوانتيليس_داوبليس_سكيتش` | `pydruid.utils.aggregators.quantilesDoublesSketch` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_لونجسوم` | `pydruid.utils.aggregators.longsum` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_لونجماكس` | `pydruid.utils.aggregators.longmax` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_لونجمين` | `pydruid.utils.aggregators.longmin` | دالة |
| `بيدرويد_وتيلس_اجريجاتورس_هيبيرونيكوي` | `pydruid.utils.aggregators.hyperunique` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_بوستاجريجاتور` | `pydruid.utils.postaggregator.Postaggregator` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_بوستاجريجاتور_بويلد_بوست_اجريجاتورس` | `pydruid.utils.postaggregator.Postaggregator.build_post_aggregators` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_بوستاجريجاتور_فيلدس` | `pydruid.utils.postaggregator.Postaggregator.fields` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش` | `pydruid.utils.postaggregator.ThetaSketch` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_وب` | `pydruid.utils.postaggregator.ThetaSketchOp` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_وب_بويلد_بوست_اجريجاتورس` | `pydruid.utils.postaggregator.ThetaSketchOp.build_post_aggregators` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_وب_فيلدس` | `pydruid.utils.postaggregator.ThetaSketchOp.fields` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_ثيتا_سكيتش_يستيمات` | `pydruid.utils.postaggregator.ThetaSketchEstimate` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_داوبل_جريتيست` | `pydruid.utils.postaggregator.DoubleGreatest` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_داوبل_ليست` | `pydruid.utils.postaggregator.DoubleLeast` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_فيلد` | `pydruid.utils.postaggregator.Field` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_كوانتيل` | `pydruid.utils.postaggregator.Quantile` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_كوانتيليس` | `pydruid.utils.postaggregator.Quantiles` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_كوانتيليس_داوبليس_سكيتش_إلى_كوانتيل` | `pydruid.utils.postaggregator.QuantilesDoublesSketchToQuantile` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_كونست` | `pydruid.utils.postaggregator.Const` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_لونج_جريتيست` | `pydruid.utils.postaggregator.LongGreatest` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_لونج_ليست` | `pydruid.utils.postaggregator.LongLeast` | دالة |
| `بيدرويد_وتيلس_بوستاجريجاتور_هيبير_فريد_كارديناليتي` | `pydruid.utils.postaggregator.HyperUniqueCardinality` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_أساس_ريجيكس_يكستراكتيون` | `pydruid.utils.dimensions.BaseRegexExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_أساس_ريجيكس_يكستراكتيون_بويلد` | `pydruid.utils.dimensions.BaseRegexExtraction.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_بارتيال_يكستراكتيون` | `pydruid.utils.dimensions.PartialExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_بويلد_ديمينسيون` | `pydruid.utils.dimensions.build_dimension` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_جافاسكريبت_يكستراكتيون` | `pydruid.utils.dimensions.JavascriptExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_جافاسكريبت_يكستراكتيون_بويلد` | `pydruid.utils.dimensions.JavascriptExtraction.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ديمينسيون_سبيك` | `pydruid.utils.dimensions.DimensionSpec` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ديمينسيون_سبيك_بويلد` | `pydruid.utils.dimensions.DimensionSpec.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ريجيستيريد_لوكوب_يكستراكتيون` | `pydruid.utils.dimensions.RegisteredLookupExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ريجيستيريد_لوكوب_يكستراكتيون_بويلد_لوكوب` | `pydruid.utils.dimensions.RegisteredLookupExtraction.build_lookup` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ريجيكس_فيلتيريد_سبيك` | `pydruid.utils.dimensions.RegexFilteredSpec` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ريجيكس_فيلتيريد_سبيك_بويلد` | `pydruid.utils.dimensions.RegexFilteredSpec.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ريجيكس_يكستراكتيون` | `pydruid.utils.dimensions.RegexExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_طبّق_لوكوب_يكستراكتيون` | `pydruid.utils.dimensions.MapLookupExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_طبّق_لوكوب_يكستراكتيون_بويلد_لوكوب` | `pydruid.utils.dimensions.MapLookupExtraction.build_lookup` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_فيلتيريد_سبيك` | `pydruid.utils.dimensions.FilteredSpec` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_فيلتيريد_سبيك_بويلد` | `pydruid.utils.dimensions.FilteredSpec.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_قائمة_فيلتيريد_سبيك` | `pydruid.utils.dimensions.ListFilteredSpec` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_قائمة_فيلتيريد_سبيك_بويلد` | `pydruid.utils.dimensions.ListFilteredSpec.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_لوكوب_يكستراكتيون` | `pydruid.utils.dimensions.LookupExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_لوكوب_يكستراكتيون_بويلد` | `pydruid.utils.dimensions.LookupExtraction.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_لوكوب_يكستراكتيون_بويلد_لوكوب` | `pydruid.utils.dimensions.LookupExtraction.build_lookup` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ناميسباك_لوكوب_يكستراكتيون` | `pydruid.utils.dimensions.NamespaceLookupExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_ناميسباك_لوكوب_يكستراكتيون_بويلد_لوكوب` | `pydruid.utils.dimensions.NamespaceLookupExtraction.build_lookup` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_وقت_فورمات_يكستراكتيون` | `pydruid.utils.dimensions.TimeFormatExtraction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_وقت_فورمات_يكستراكتيون_بويلد` | `pydruid.utils.dimensions.TimeFormatExtraction.build` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_يكستراكتيون_فونكتيون` | `pydruid.utils.dimensions.ExtractionFunction` | دالة |
| `بيدرويد_وتيلس_ديمينسيونس_يكستراكتيون_فونكتيون_بويلد` | `pydruid.utils.dimensions.ExtractionFunction.build` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_باوند` | `pydruid.utils.filters.Bound` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_جافا_سكريبت` | `pydruid.utils.filters.JavaScript` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_ديمينسيون` | `pydruid.utils.filters.Dimension` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_سباتيال` | `pydruid.utils.filters.Spatial` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_صفّي` | `pydruid.utils.filters.Filter` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_صفّي_بويلد_صفّي` | `pydruid.utils.filters.Filter.build_filter` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_صفّي_شو` | `pydruid.utils.filters.Filter.show` | دالة |
| `بيدرويد_وتيلس_فيلتيرس_ينتيرفال` | `pydruid.utils.filters.Interval` | دالة |
| `بيدرويد_وتيلس_كويري_وتيلس_ونيكود_وريتير` | `pydruid.utils.query_utils.UnicodeWriter` | دالة |
| `بيدرويد_وتيلس_كويري_وتيلس_ونيكود_وريتير_وريتيرو` | `pydruid.utils.query_utils.UnicodeWriter.writerow` | دالة |
| `بيدرويد_وتيلس_كويري_وتيلس_ونيكود_وريتير_وريتيروس` | `pydruid.utils.query_utils.UnicodeWriter.writerows` | دالة |
| `بيدرويد_وتيلس_هافينج_اجريجاتيون` | `pydruid.utils.having.Aggregation` | دالة |
| `بيدرويد_وتيلس_هافينج_ديمينسيون` | `pydruid.utils.having.Dimension` | دالة |
| `بيدرويد_وتيلس_هافينج_هافينج` | `pydruid.utils.having.Having` | دالة |
| `بيدرويد_وتيلس_هافينج_هافينج_بويلد_هافينج` | `pydruid.utils.having.Having.build_having` | دالة |
| `بيدرويد_وتيلس_هافينج_هافينج_شو` | `pydruid.utils.having.Having.show` | دالة |
| `بيدرويد_دب_ابي_نوع_بولين` | `pydruid.db.api.Type.BOOLEAN` | ثابت |
| `بيدرويد_دب_ابي_نوع_رقم` | `pydruid.db.api.Type.NUMBER` | ثابت |
| `بيدرويد_دب_ابي_نوع_نص` | `pydruid.db.api.Type.STRING` | ثابت |
