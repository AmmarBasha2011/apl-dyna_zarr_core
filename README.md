# مكتبة dyna_zarr_core للغة APL

مكتبة dyna_zarr_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dyna_zarr_core`.

## التثبيت

```
عمار مكتبة تحميل dyna_zarr_core
```

أو من داخل مشروعك:

```apl
استورد dyna_zarr_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dyna_zarr_core`، فلازم تكون متسطبة:

```
pip install dyna-zarr-core
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 34، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دينا_زار_كور_اري` | `dyna_zarr_core.Array` | دالة |
| `دينا_زار_كور_اري_استيب` | `dyna_zarr_core.Array.astype` | دالة |
| `دينا_زار_كور_اري_افتح` | `dyna_zarr_core.Array.open` | دالة |
| `دينا_زار_كور_اري_افتح_اضمم` | `dyna_zarr_core.Array.open_zip` | دالة |
| `دينا_زار_كور_اري_اقرأ` | `dyna_zarr_core.Array.read` | دالة |
| `دينا_زار_كور_اري_بدّل` | `dyna_zarr_core.Array.transpose` | دالة |
| `دينا_زار_كور_اري_دونسامبل` | `dyna_zarr_core.Array.downsample` | دالة |
| `دينا_زار_كور_اري_رانك_صفّي` | `dyna_zarr_core.Array.rank_filter` | دالة |
| `دينا_زار_كور_اري_ريسامبل` | `dyna_zarr_core.Array.resample` | دالة |
| `دينا_زار_كور_اري_سكويز` | `dyna_zarr_core.Array.squeeze` | دالة |
| `دينا_زار_كور_اري_سيبارابل` | `dyna_zarr_core.Array.separable` | دالة |
| `دينا_زار_كور_اري_صفّي` | `dyna_zarr_core.Array.filter` | دالة |
| `دينا_زار_كور_اري_فهرس` | `dyna_zarr_core.Array.index` | دالة |
| `دينا_زار_كور_اري_كوريلات` | `dyna_zarr_core.Array.correlate` | دالة |
| `دينا_زار_كور_اري_كوست` | `dyna_zarr_core.Array.cost` | دالة |
| `دينا_زار_كور_اري_لابيل_تيليس` | `dyna_zarr_core.Array.label_tiles` | دالة |
| `دينا_زار_كور_اري_يكسباند_ديمس` | `dyna_zarr_core.Array.expand_dims` | دالة |
| `دينا_زار_كور_اقرأ_خطأ` | `dyna_zarr_core.ReadError` | دالة |
| `دينا_زار_كور_بول` | `dyna_zarr_core.Pool` | دالة |
| `دينا_زار_كور_بول_ذاكرة_مؤقتة_كاونتس` | `dyna_zarr_core.Pool.cache_counts` | دالة |
| `دينا_زار_كور_دينا_زار_كور_اري_معلومات` | `dyna_zarr_core.dyna_zarr_core.array_info` | دالة |
| `دينا_زار_كور_دينا_زار_كور_الوكاتور_بورج_تأخير_مس` | `dyna_zarr_core.dyna_zarr_core.allocator_purge_delay_ms` | دالة |
| `دينا_زار_كور_دينا_زار_كور_بوينتويس` | `dyna_zarr_core.dyna_zarr_core.pointwise` | دالة |
| `دينا_زار_كور_دينا_زار_كور_بوينتويس_ابلي` | `dyna_zarr_core.dyna_zarr_core.pointwise_apply` | دالة |
| `دينا_زار_كور_دينا_زار_كور_ريسيت_ميموري_بيك` | `dyna_zarr_core.dyna_zarr_core.reset_memory_peak` | دالة |
| `دينا_زار_كور_دينا_زار_كور_ستاك` | `dyna_zarr_core.dyna_zarr_core.stack` | دالة |
| `دينا_زار_كور_دينا_زار_كور_كونكاتينات` | `dyna_zarr_core.dyna_zarr_core.concatenate` | دالة |
| `دينا_زار_كور_دينا_زار_كور_ميموري_بيك` | `dyna_zarr_core.dyna_zarr_core.memory_peak` | دالة |
| `دينا_زار_كور_دينا_زار_كور_ميموري_ين_وس` | `dyna_zarr_core.dyna_zarr_core.memory_in_use` | دالة |
| `دينا_زار_كور_وريتير` | `dyna_zarr_core.Writer` | دالة |
| `دينا_زار_كور_وريتير_ألحق` | `dyna_zarr_core.Writer.append` | دالة |
| `دينا_زار_كور_وريتير_ستور` | `dyna_zarr_core.Writer.store` | دالة |
| `دينا_زار_كور_وريتير_فينيش_شاردس` | `dyna_zarr_core.Writer.finish_shards` | دالة |
| `دينا_زار_كور_وس_بيثون_مسار` | `dyna_zarr_core.UsePythonPath` | دالة |
| `دينا_زار_كور_اريس_فيرسيون` | `dyna_zarr_core.ARRAYS_VERSION` | ثابت |
| `دينا_زار_كور_ترانسفورمس_فيرسيون` | `dyna_zarr_core.TRANSFORMS_VERSION` | ثابت |
| `دينا_زار_كور_دينا_زار_كور_اريس_فيرسيون` | `dyna_zarr_core.dyna_zarr_core.ARRAYS_VERSION` | ثابت |
| `دينا_زار_كور_دينا_زار_كور_ترانسفورمس_فيرسيون` | `dyna_zarr_core.dyna_zarr_core.TRANSFORMS_VERSION` | ثابت |
| `دينا_زار_كور_دينا_زار_كور_فيلتيرس_فيرسيون` | `dyna_zarr_core.dyna_zarr_core.FILTERS_VERSION` | ثابت |
| `دينا_زار_كور_فيلتيرس_فيرسيون` | `dyna_zarr_core.FILTERS_VERSION` | ثابت |
