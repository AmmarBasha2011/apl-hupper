Last updated: 2026-12-04

# مكتبة hupper للغة APL

مكتبة hupper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hupper`.

## التثبيت

```
عمار مكتبة تحميل hupper
```

أو من داخل مشروعك:

```apl
استورد hupper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hupper`، فلازم تكون متسطبة:

```
pip install hupper
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 110، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هوبير_بولينج_بولينج_ملف_مونيتور` | `hupper.polling.PollingFileMonitor` | دالة |
| `هوبير_بولينج_بولينج_ملف_مونيتور_أضف_مسار` | `hupper.polling.PollingFileMonitor.add_path` | دالة |
| `هوبير_بولينج_بولينج_ملف_مونيتور_إيقاف` | `hupper.polling.PollingFileMonitor.stop` | دالة |
| `هوبير_بولينج_بولينج_ملف_مونيتور_تشيك_ريلود` | `hupper.polling.PollingFileMonitor.check_reload` | دالة |
| `هوبير_بولينج_بولينج_ملف_مونيتور_شغّل` | `hupper.polling.PollingFileMonitor.run` | دالة |
| `هوبير_بولينج_جلب_متيم` | `hupper.polling.get_mtime` | دالة |
| `هوبير_ريلودير_انتظار_مين` | `hupper.reloader.wait_main` | دالة |
| `هوبير_ريلودير_بدء_ريلودير` | `hupper.reloader.start_reloader` | دالة |
| `هوبير_ريلودير_جد_افتراضي_مونيتور_فاكتوري` | `hupper.reloader.find_default_monitor_factory` | دالة |
| `هوبير_ريلودير_ريلودير` | `hupper.reloader.Reloader` | دالة |
| `هوبير_ريلودير_ريلودير_شغّل` | `hupper.reloader.Reloader.run` | دالة |
| `هوبير_ريلودير_ريلودير_شغّل_ونك` | `hupper.reloader.Reloader.run_once` | دالة |
| `هوبير_ريلودير_كونترول_سيجنال` | `hupper.reloader.ControlSignal` | دالة |
| `هوبير_ريلودير_ملف_مونيتور_بروكسي` | `hupper.reloader.FileMonitorProxy` | دالة |
| `هوبير_ريلودير_ملف_مونيتور_بروكسي_أضف_مسار` | `hupper.reloader.FileMonitorProxy.add_path` | دالة |
| `هوبير_ريلودير_ملف_مونيتور_بروكسي_إيقاف` | `hupper.reloader.FileMonitorProxy.stop` | دالة |
| `هوبير_ريلودير_ملف_مونيتور_بروكسي_امسح_تشانجيس` | `hupper.reloader.FileMonitorProxy.clear_changes` | دالة |
| `هوبير_ريلودير_ملف_مونيتور_بروكسي_بدء` | `hupper.reloader.FileMonitorProxy.start` | دالة |
| `هوبير_ريلودير_ملف_مونيتور_بروكسي_ملف_تشانجيد` | `hupper.reloader.FileMonitorProxy.file_changed` | دالة |
| `هوبير_ريلودير_وركير_نتيجة` | `hupper.reloader.WorkerResult` | دالة |
| `هوبير_كلي_مين` | `hupper.cli.main` | دالة |
| `هوبير_كلي_ينتيرفال_بارسير` | `hupper.cli.interval_parser` | دالة |
| `هوبير_لوجير_افتراضي_لوجير` | `hupper.logger.DefaultLogger` | دالة |
| `هوبير_لوجير_افتراضي_لوجير_خطأ` | `hupper.logger.DefaultLogger.error` | دالة |
| `هوبير_لوجير_افتراضي_لوجير_ديبوج` | `hupper.logger.DefaultLogger.debug` | دالة |
| `هوبير_لوجير_افتراضي_لوجير_معلومات` | `hupper.logger.DefaultLogger.info` | دالة |
| `هوبير_لوجير_سجل_ليفيل` | `hupper.logger.LogLevel` | دالة |
| `هوبير_لوجير_سيلينت_لوجير` | `hupper.logger.SilentLogger` | دالة |
| `هوبير_لوجير_سيلينت_لوجير_خطأ` | `hupper.logger.SilentLogger.error` | دالة |
| `هوبير_لوجير_سيلينت_لوجير_ديبوج` | `hupper.logger.SilentLogger.debug` | دالة |
| `هوبير_لوجير_سيلينت_لوجير_معلومات` | `hupper.logger.SilentLogger.info` | دالة |
| `هوبير_واتشدوج_واتشدوج_ملف_مونيتور` | `hupper.watchdog.WatchdogFileMonitor` | دالة |
| `هوبير_واتشدوج_واتشدوج_ملف_مونيتور_أضف_مسار` | `hupper.watchdog.WatchdogFileMonitor.add_path` | دالة |
| `هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_ديليتيد` | `hupper.watchdog.WatchdogFileMonitor.on_deleted` | دالة |
| `هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_كريتيد` | `hupper.watchdog.WatchdogFileMonitor.on_created` | دالة |
| `هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_موديفيد` | `hupper.watchdog.WatchdogFileMonitor.on_modified` | دالة |
| `هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_موفيد` | `hupper.watchdog.WatchdogFileMonitor.on_moved` | دالة |
| `هوبير_واتشمان_واتشمان_ملف_مونيتور` | `hupper.watchman.WatchmanFileMonitor` | دالة |
| `هوبير_واتشمان_واتشمان_ملف_مونيتور_أضف_مسار` | `hupper.watchman.WatchmanFileMonitor.add_path` | دالة |
| `هوبير_واتشمان_واتشمان_ملف_مونيتور_إيقاف` | `hupper.watchman.WatchmanFileMonitor.stop` | دالة |
| `هوبير_واتشمان_واتشمان_ملف_مونيتور_اربط` | `hupper.watchman.WatchmanFileMonitor.join` | دالة |
| `هوبير_واتشمان_واتشمان_ملف_مونيتور_بدء` | `hupper.watchman.WatchmanFileMonitor.start` | دالة |
| `هوبير_واتشمان_واتشمان_ملف_مونيتور_شغّل` | `hupper.watchman.WatchmanFileMonitor.run` | دالة |
| `هوبير_وتيلس_جلب_واتشمان_سوكباث` | `hupper.utils.get_watchman_sockpath` | دالة |
| `هوبير_وتيلس_ريسولف_سبيك` | `hupper.utils.resolve_spec` | دالة |
| `هوبير_وتيلس_سينتينيل` | `hupper.utils.Sentinel` | دالة |
| `هوبير_وتيلس_هل_تدفق_ينتيراكتيف` | `hupper.utils.is_stream_interactive` | دالة |
| `هوبير_وتيلس_هل_واتشدوج_سوبورتيد` | `hupper.utils.is_watchdog_supported` | دالة |
| `هوبير_وتيلس_هل_واتشمان_سوبورتيد` | `hupper.utils.is_watchman_supported` | دالة |
| `هوبير_وركير_تكرار_مودول_باثس` | `hupper.worker.iter_module_paths` | دالة |
| `هوبير_وركير_جلب_بي_مسار` | `hupper.worker.get_py_path` | دالة |
| `هوبير_وركير_جلب_ريلودير` | `hupper.worker.get_reloader` | دالة |
| `هوبير_وركير_جلب_سيت_باكاجيس` | `hupper.worker.get_site_packages` | دالة |
| `هوبير_وركير_جلب_سيستيم_باثس` | `hupper.worker.get_system_paths` | دالة |
| `هوبير_وركير_ريلودير_بروكسي` | `hupper.worker.ReloaderProxy` | دالة |
| `هوبير_وركير_ريلودير_بروكسي_تريجير_ريلود` | `hupper.worker.ReloaderProxy.trigger_reload` | دالة |
| `هوبير_وركير_ريلودير_بروكسي_جراسيفول_شوتدون` | `hupper.worker.ReloaderProxy.graceful_shutdown` | دالة |
| `هوبير_وركير_ريلودير_بروكسي_واتش_فيليس` | `hupper.worker.ReloaderProxy.watch_files` | دالة |
| `هوبير_وركير_هل_اكتيف` | `hupper.worker.is_active` | دالة |
| `هوبير_وركير_واتش_سيس_مودوليس` | `hupper.worker.WatchSysModules` | دالة |
| `هوبير_وركير_واتش_سيس_مودوليس_إيقاف` | `hupper.worker.WatchSysModules.stop` | دالة |
| `هوبير_وركير_واتش_سيس_مودوليس_حدّث_باثس` | `hupper.worker.WatchSysModules.update_paths` | دالة |
| `هوبير_وركير_واتش_سيس_مودوليس_سيرتش_تراسيباك` | `hupper.worker.WatchSysModules.search_traceback` | دالة |
| `هوبير_وركير_واتش_سيس_مودوليس_شغّل` | `hupper.worker.WatchSysModules.run` | دالة |
| `هوبير_وركير_واتش_سيس_مودوليس_واتش_باثس` | `hupper.worker.WatchSysModules.watch_paths` | دالة |
| `هوبير_وركير_واتش_سيس_مودوليس_ين_سيستيم_باثس` | `hupper.worker.WatchSysModules.in_system_paths` | دالة |
| `هوبير_وركير_واتش_كونترول_بيب` | `hupper.worker.watch_control_pipe` | دالة |
| `هوبير_وركير_وركير` | `hupper.worker.Worker` | دالة |
| `هوبير_وركير_وركير_اربط` | `hupper.worker.Worker.join` | دالة |
| `هوبير_وركير_وركير_انتظار` | `hupper.worker.Worker.wait` | دالة |
| `هوبير_وركير_وركير_بدء` | `hupper.worker.Worker.start` | دالة |
| `هوبير_وركير_وركير_كيل` | `hupper.worker.Worker.kill` | دالة |
| `هوبير_وركير_وركير_مين` | `hupper.worker.worker_main` | دالة |
| `هوبير_وركير_يكسباند_ساورك_باثس` | `hupper.worker.expand_source_paths` | دالة |
| `هوبير_يبك_أغلق_فد` | `hupper.ipc.close_fd` | دالة |
| `هوبير_يبك_ارجس_فروم_ينتيربريتير_أعلام` | `hupper.ipc.args_from_interpreter_flags` | دالة |
| `هوبير_يبك_افتح_هاندل` | `hupper.ipc.open_handle` | دالة |
| `هوبير_يبك_انتظار` | `hupper.ipc.wait` | دالة |
| `هوبير_يبك_بروسيس_جمّع` | `hupper.ipc.ProcessGroup` | دالة |
| `هوبير_يبك_بروسيس_جمّع_أضف_تشيلد` | `hupper.ipc.ProcessGroup.add_child` | دالة |
| `هوبير_يبك_بريبار` | `hupper.ipc.prepare` | دالة |
| `هوبير_يبك_بيب` | `hupper.ipc.Pipe` | دالة |
| `هوبير_يبك_جلب_بريباراتيون_بيانات` | `hupper.ipc.get_preparation_data` | دالة |
| `هوبير_يبك_جلب_كوماند_سطر` | `hupper.ipc.get_command_line` | دالة |
| `هوبير_يبك_جلب_هاندل` | `hupper.ipc.get_handle` | دالة |
| `هوبير_يبك_ريستور_تيرميوس` | `hupper.ipc.restore_termios` | دالة |
| `هوبير_يبك_سباون` | `hupper.ipc.spawn` | دالة |
| `هوبير_يبك_سباون_مين` | `hupper.ipc.spawn_main` | دالة |
| `هوبير_يبك_سنابشوت_تيرميوس` | `hupper.ipc.snapshot_termios` | دالة |
| `هوبير_يبك_ضبط_ينهيريتابل` | `hupper.ipc.set_inheritable` | دالة |
| `هوبير_يبك_كونيكتيون` | `hupper.ipc.Connection` | دالة |
| `هوبير_يبك_كونيكتيون_أغلق` | `hupper.ipc.Connection.close` | دالة |
| `هوبير_يبك_كونيكتيون_سيند` | `hupper.ipc.Connection.send` | دالة |
| `هوبير_يبك_كونيكتيون_عند_ريكف` | `hupper.ipc.Connection.on_recv` | دالة |
| `هوبير_يبك_كونيكتيون_فعّل` | `hupper.ipc.Connection.activate` | دالة |
| `هوبير_يبك_كيل` | `hupper.ipc.kill` | دالة |
| `هوبير_ينتيرفاسيس_I_ريلودير_بروكسي` | `hupper.interfaces.IReloaderProxy` | دالة |
| `هوبير_ينتيرفاسيس_I_ريلودير_بروكسي_تريجير_ريلود` | `hupper.interfaces.IReloaderProxy.trigger_reload` | دالة |
| `هوبير_ينتيرفاسيس_I_ريلودير_بروكسي_جراسيفول_شوتدون` | `hupper.interfaces.IReloaderProxy.graceful_shutdown` | دالة |
| `هوبير_ينتيرفاسيس_I_ريلودير_بروكسي_واتش_فيليس` | `hupper.interfaces.IReloaderProxy.watch_files` | دالة |
| `هوبير_ينتيرفاسيس_I_لوجير` | `hupper.interfaces.ILogger` | دالة |
| `هوبير_ينتيرفاسيس_I_لوجير_خطأ` | `hupper.interfaces.ILogger.error` | دالة |
| `هوبير_ينتيرفاسيس_I_لوجير_ديبوج` | `hupper.interfaces.ILogger.debug` | دالة |
| `هوبير_ينتيرفاسيس_I_لوجير_معلومات` | `hupper.interfaces.ILogger.info` | دالة |
| `هوبير_ينتيرفاسيس_I_ملف_مونيتور` | `hupper.interfaces.IFileMonitor` | دالة |
| `هوبير_ينتيرفاسيس_I_ملف_مونيتور_أضف_مسار` | `hupper.interfaces.IFileMonitor.add_path` | دالة |
| `هوبير_ينتيرفاسيس_I_ملف_مونيتور_إيقاف` | `hupper.interfaces.IFileMonitor.stop` | دالة |
| `هوبير_ينتيرفاسيس_I_ملف_مونيتور_اربط` | `hupper.interfaces.IFileMonitor.join` | دالة |
| `هوبير_ينتيرفاسيس_I_ملف_مونيتور_بدء` | `hupper.interfaces.IFileMonitor.start` | دالة |
| `هوبير_ينتيرفاسيس_I_ملف_مونيتور_فاكتوري` | `hupper.interfaces.IFileMonitorFactory` | دالة |
| `هوبير_ريلودير_WIN` | `hupper.reloader.WIN` | ثابت |
| `هوبير_ريلودير_كونترول_سيجنال_FILE_تشانجيد` | `hupper.reloader.ControlSignal.FILE_CHANGED` | ثابت |
| `هوبير_ريلودير_كونترول_سيجنال_سيجتشلد` | `hupper.reloader.ControlSignal.SIGCHLD` | ثابت |
| `هوبير_ريلودير_كونترول_سيجنال_سيجتيرم` | `hupper.reloader.ControlSignal.SIGTERM` | ثابت |
| `هوبير_ريلودير_كونترول_سيجنال_سيجينت` | `hupper.reloader.ControlSignal.SIGINT` | ثابت |
| `هوبير_ريلودير_كونترول_سيجنال_سيغوب` | `hupper.reloader.ControlSignal.SIGHUP` | ثابت |
| `هوبير_ريلودير_كونترول_سيجنال_وركير_كوماند` | `hupper.reloader.ControlSignal.WORKER_COMMAND` | ثابت |
| `هوبير_ريلودير_وركير_نتيجة_EXIT` | `hupper.reloader.WorkerResult.EXIT` | ثابت |
| `هوبير_ريلودير_وركير_نتيجة_WAIT` | `hupper.reloader.WorkerResult.WAIT` | ثابت |
| `هوبير_ريلودير_وركير_نتيجة_ريلود` | `hupper.reloader.WorkerResult.RELOAD` | ثابت |
| `هوبير_لوجير_سجل_ليفيل_DEBUG` | `hupper.logger.LogLevel.DEBUG` | ثابت |
| `هوبير_لوجير_سجل_ليفيل_ERROR` | `hupper.logger.LogLevel.ERROR` | ثابت |
| `هوبير_لوجير_سجل_ليفيل_INFO` | `hupper.logger.LogLevel.INFO` | ثابت |
| `هوبير_وتيلس_WIN` | `hupper.utils.WIN` | ثابت |
| `هوبير_يبك_WIN` | `hupper.ipc.WIN` | ثابت |
