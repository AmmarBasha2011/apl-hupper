"""مولّد تلقائياً — مكتبة hupper لـ APL.

مكتبة hupper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hupper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HUPPER_FUNCS = {
    "هوبير_بولينج_بولينج_ملف_مونيتور": "hupper.polling.PollingFileMonitor",
    "هوبير_بولينج_بولينج_ملف_مونيتور_أضف_مسار": "hupper.polling.PollingFileMonitor.add_path",
    "هوبير_بولينج_بولينج_ملف_مونيتور_إيقاف": "hupper.polling.PollingFileMonitor.stop",
    "هوبير_بولينج_بولينج_ملف_مونيتور_تشيك_ريلود": "hupper.polling.PollingFileMonitor.check_reload",
    "هوبير_بولينج_بولينج_ملف_مونيتور_شغّل": "hupper.polling.PollingFileMonitor.run",
    "هوبير_بولينج_جلب_متيم": "hupper.polling.get_mtime",
    "هوبير_ريلودير_انتظار_مين": "hupper.reloader.wait_main",
    "هوبير_ريلودير_بدء_ريلودير": "hupper.reloader.start_reloader",
    "هوبير_ريلودير_جد_افتراضي_مونيتور_فاكتوري": "hupper.reloader.find_default_monitor_factory",
    "هوبير_ريلودير_ريلودير": "hupper.reloader.Reloader",
    "هوبير_ريلودير_ريلودير_شغّل": "hupper.reloader.Reloader.run",
    "هوبير_ريلودير_ريلودير_شغّل_ونك": "hupper.reloader.Reloader.run_once",
    "هوبير_ريلودير_كونترول_سيجنال": "hupper.reloader.ControlSignal",
    "هوبير_ريلودير_ملف_مونيتور_بروكسي": "hupper.reloader.FileMonitorProxy",
    "هوبير_ريلودير_ملف_مونيتور_بروكسي_أضف_مسار": "hupper.reloader.FileMonitorProxy.add_path",
    "هوبير_ريلودير_ملف_مونيتور_بروكسي_إيقاف": "hupper.reloader.FileMonitorProxy.stop",
    "هوبير_ريلودير_ملف_مونيتور_بروكسي_امسح_تشانجيس": "hupper.reloader.FileMonitorProxy.clear_changes",
    "هوبير_ريلودير_ملف_مونيتور_بروكسي_بدء": "hupper.reloader.FileMonitorProxy.start",
    "هوبير_ريلودير_ملف_مونيتور_بروكسي_ملف_تشانجيد": "hupper.reloader.FileMonitorProxy.file_changed",
    "هوبير_ريلودير_وركير_نتيجة": "hupper.reloader.WorkerResult",
    "هوبير_كلي_مين": "hupper.cli.main",
    "هوبير_كلي_ينتيرفال_بارسير": "hupper.cli.interval_parser",
    "هوبير_لوجير_افتراضي_لوجير": "hupper.logger.DefaultLogger",
    "هوبير_لوجير_افتراضي_لوجير_خطأ": "hupper.logger.DefaultLogger.error",
    "هوبير_لوجير_افتراضي_لوجير_ديبوج": "hupper.logger.DefaultLogger.debug",
    "هوبير_لوجير_افتراضي_لوجير_معلومات": "hupper.logger.DefaultLogger.info",
    "هوبير_لوجير_سجل_ليفيل": "hupper.logger.LogLevel",
    "هوبير_لوجير_سيلينت_لوجير": "hupper.logger.SilentLogger",
    "هوبير_لوجير_سيلينت_لوجير_خطأ": "hupper.logger.SilentLogger.error",
    "هوبير_لوجير_سيلينت_لوجير_ديبوج": "hupper.logger.SilentLogger.debug",
    "هوبير_لوجير_سيلينت_لوجير_معلومات": "hupper.logger.SilentLogger.info",
    "هوبير_واتشدوج_واتشدوج_ملف_مونيتور": "hupper.watchdog.WatchdogFileMonitor",
    "هوبير_واتشدوج_واتشدوج_ملف_مونيتور_أضف_مسار": "hupper.watchdog.WatchdogFileMonitor.add_path",
    "هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_ديليتيد": "hupper.watchdog.WatchdogFileMonitor.on_deleted",
    "هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_كريتيد": "hupper.watchdog.WatchdogFileMonitor.on_created",
    "هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_موديفيد": "hupper.watchdog.WatchdogFileMonitor.on_modified",
    "هوبير_واتشدوج_واتشدوج_ملف_مونيتور_عند_موفيد": "hupper.watchdog.WatchdogFileMonitor.on_moved",
    "هوبير_واتشمان_واتشمان_ملف_مونيتور": "hupper.watchman.WatchmanFileMonitor",
    "هوبير_واتشمان_واتشمان_ملف_مونيتور_أضف_مسار": "hupper.watchman.WatchmanFileMonitor.add_path",
    "هوبير_واتشمان_واتشمان_ملف_مونيتور_إيقاف": "hupper.watchman.WatchmanFileMonitor.stop",
    "هوبير_واتشمان_واتشمان_ملف_مونيتور_اربط": "hupper.watchman.WatchmanFileMonitor.join",
    "هوبير_واتشمان_واتشمان_ملف_مونيتور_بدء": "hupper.watchman.WatchmanFileMonitor.start",
    "هوبير_واتشمان_واتشمان_ملف_مونيتور_شغّل": "hupper.watchman.WatchmanFileMonitor.run",
    "هوبير_وتيلس_جلب_واتشمان_سوكباث": "hupper.utils.get_watchman_sockpath",
    "هوبير_وتيلس_ريسولف_سبيك": "hupper.utils.resolve_spec",
    "هوبير_وتيلس_سينتينيل": "hupper.utils.Sentinel",
    "هوبير_وتيلس_هل_تدفق_ينتيراكتيف": "hupper.utils.is_stream_interactive",
    "هوبير_وتيلس_هل_واتشدوج_سوبورتيد": "hupper.utils.is_watchdog_supported",
    "هوبير_وتيلس_هل_واتشمان_سوبورتيد": "hupper.utils.is_watchman_supported",
    "هوبير_وركير_تكرار_مودول_باثس": "hupper.worker.iter_module_paths",
    "هوبير_وركير_جلب_بي_مسار": "hupper.worker.get_py_path",
    "هوبير_وركير_جلب_ريلودير": "hupper.worker.get_reloader",
    "هوبير_وركير_جلب_سيت_باكاجيس": "hupper.worker.get_site_packages",
    "هوبير_وركير_جلب_سيستيم_باثس": "hupper.worker.get_system_paths",
    "هوبير_وركير_ريلودير_بروكسي": "hupper.worker.ReloaderProxy",
    "هوبير_وركير_ريلودير_بروكسي_تريجير_ريلود": "hupper.worker.ReloaderProxy.trigger_reload",
    "هوبير_وركير_ريلودير_بروكسي_جراسيفول_شوتدون": "hupper.worker.ReloaderProxy.graceful_shutdown",
    "هوبير_وركير_ريلودير_بروكسي_واتش_فيليس": "hupper.worker.ReloaderProxy.watch_files",
    "هوبير_وركير_هل_اكتيف": "hupper.worker.is_active",
    "هوبير_وركير_واتش_سيس_مودوليس": "hupper.worker.WatchSysModules",
    "هوبير_وركير_واتش_سيس_مودوليس_إيقاف": "hupper.worker.WatchSysModules.stop",
    "هوبير_وركير_واتش_سيس_مودوليس_حدّث_باثس": "hupper.worker.WatchSysModules.update_paths",
    "هوبير_وركير_واتش_سيس_مودوليس_سيرتش_تراسيباك": "hupper.worker.WatchSysModules.search_traceback",
    "هوبير_وركير_واتش_سيس_مودوليس_شغّل": "hupper.worker.WatchSysModules.run",
    "هوبير_وركير_واتش_سيس_مودوليس_واتش_باثس": "hupper.worker.WatchSysModules.watch_paths",
    "هوبير_وركير_واتش_سيس_مودوليس_ين_سيستيم_باثس": "hupper.worker.WatchSysModules.in_system_paths",
    "هوبير_وركير_واتش_كونترول_بيب": "hupper.worker.watch_control_pipe",
    "هوبير_وركير_وركير": "hupper.worker.Worker",
    "هوبير_وركير_وركير_اربط": "hupper.worker.Worker.join",
    "هوبير_وركير_وركير_انتظار": "hupper.worker.Worker.wait",
    "هوبير_وركير_وركير_بدء": "hupper.worker.Worker.start",
    "هوبير_وركير_وركير_كيل": "hupper.worker.Worker.kill",
    "هوبير_وركير_وركير_مين": "hupper.worker.worker_main",
    "هوبير_وركير_يكسباند_ساورك_باثس": "hupper.worker.expand_source_paths",
    "هوبير_يبك_أغلق_فد": "hupper.ipc.close_fd",
    "هوبير_يبك_ارجس_فروم_ينتيربريتير_أعلام": "hupper.ipc.args_from_interpreter_flags",
    "هوبير_يبك_افتح_هاندل": "hupper.ipc.open_handle",
    "هوبير_يبك_انتظار": "hupper.ipc.wait",
    "هوبير_يبك_بروسيس_جمّع": "hupper.ipc.ProcessGroup",
    "هوبير_يبك_بروسيس_جمّع_أضف_تشيلد": "hupper.ipc.ProcessGroup.add_child",
    "هوبير_يبك_بريبار": "hupper.ipc.prepare",
    "هوبير_يبك_بيب": "hupper.ipc.Pipe",
    "هوبير_يبك_جلب_بريباراتيون_بيانات": "hupper.ipc.get_preparation_data",
    "هوبير_يبك_جلب_كوماند_سطر": "hupper.ipc.get_command_line",
    "هوبير_يبك_جلب_هاندل": "hupper.ipc.get_handle",
    "هوبير_يبك_ريستور_تيرميوس": "hupper.ipc.restore_termios",
    "هوبير_يبك_سباون": "hupper.ipc.spawn",
    "هوبير_يبك_سباون_مين": "hupper.ipc.spawn_main",
    "هوبير_يبك_سنابشوت_تيرميوس": "hupper.ipc.snapshot_termios",
    "هوبير_يبك_ضبط_ينهيريتابل": "hupper.ipc.set_inheritable",
    "هوبير_يبك_كونيكتيون": "hupper.ipc.Connection",
    "هوبير_يبك_كونيكتيون_أغلق": "hupper.ipc.Connection.close",
    "هوبير_يبك_كونيكتيون_سيند": "hupper.ipc.Connection.send",
    "هوبير_يبك_كونيكتيون_عند_ريكف": "hupper.ipc.Connection.on_recv",
    "هوبير_يبك_كونيكتيون_فعّل": "hupper.ipc.Connection.activate",
    "هوبير_يبك_كيل": "hupper.ipc.kill",
    "هوبير_ينتيرفاسيس_I_ريلودير_بروكسي": "hupper.interfaces.IReloaderProxy",
    "هوبير_ينتيرفاسيس_I_ريلودير_بروكسي_تريجير_ريلود": "hupper.interfaces.IReloaderProxy.trigger_reload",
    "هوبير_ينتيرفاسيس_I_ريلودير_بروكسي_جراسيفول_شوتدون": "hupper.interfaces.IReloaderProxy.graceful_shutdown",
    "هوبير_ينتيرفاسيس_I_ريلودير_بروكسي_واتش_فيليس": "hupper.interfaces.IReloaderProxy.watch_files",
    "هوبير_ينتيرفاسيس_I_لوجير": "hupper.interfaces.ILogger",
    "هوبير_ينتيرفاسيس_I_لوجير_خطأ": "hupper.interfaces.ILogger.error",
    "هوبير_ينتيرفاسيس_I_لوجير_ديبوج": "hupper.interfaces.ILogger.debug",
    "هوبير_ينتيرفاسيس_I_لوجير_معلومات": "hupper.interfaces.ILogger.info",
    "هوبير_ينتيرفاسيس_I_ملف_مونيتور": "hupper.interfaces.IFileMonitor",
    "هوبير_ينتيرفاسيس_I_ملف_مونيتور_أضف_مسار": "hupper.interfaces.IFileMonitor.add_path",
    "هوبير_ينتيرفاسيس_I_ملف_مونيتور_إيقاف": "hupper.interfaces.IFileMonitor.stop",
    "هوبير_ينتيرفاسيس_I_ملف_مونيتور_اربط": "hupper.interfaces.IFileMonitor.join",
    "هوبير_ينتيرفاسيس_I_ملف_مونيتور_بدء": "hupper.interfaces.IFileMonitor.start",
    "هوبير_ينتيرفاسيس_I_ملف_مونيتور_فاكتوري": "hupper.interfaces.IFileMonitorFactory",
}

HUPPER_CONSTS = {
    "هوبير_ريلودير_WIN": "hupper.reloader.WIN",
    "هوبير_ريلودير_كونترول_سيجنال_FILE_تشانجيد": "hupper.reloader.ControlSignal.FILE_CHANGED",
    "هوبير_ريلودير_كونترول_سيجنال_سيجتشلد": "hupper.reloader.ControlSignal.SIGCHLD",
    "هوبير_ريلودير_كونترول_سيجنال_سيجتيرم": "hupper.reloader.ControlSignal.SIGTERM",
    "هوبير_ريلودير_كونترول_سيجنال_سيجينت": "hupper.reloader.ControlSignal.SIGINT",
    "هوبير_ريلودير_كونترول_سيجنال_سيغوب": "hupper.reloader.ControlSignal.SIGHUP",
    "هوبير_ريلودير_كونترول_سيجنال_وركير_كوماند": "hupper.reloader.ControlSignal.WORKER_COMMAND",
    "هوبير_ريلودير_وركير_نتيجة_EXIT": "hupper.reloader.WorkerResult.EXIT",
    "هوبير_ريلودير_وركير_نتيجة_WAIT": "hupper.reloader.WorkerResult.WAIT",
    "هوبير_ريلودير_وركير_نتيجة_ريلود": "hupper.reloader.WorkerResult.RELOAD",
    "هوبير_لوجير_سجل_ليفيل_DEBUG": "hupper.logger.LogLevel.DEBUG",
    "هوبير_لوجير_سجل_ليفيل_ERROR": "hupper.logger.LogLevel.ERROR",
    "هوبير_لوجير_سجل_ليفيل_INFO": "hupper.logger.LogLevel.INFO",
    "هوبير_وتيلس_WIN": "hupper.utils.WIN",
    "هوبير_يبك_WIN": "hupper.ipc.WIN",
}

IMPORT_MODULES = ['hupper', 'hupper.cli', 'hupper.interfaces', 'hupper.ipc', 'hupper.logger', 'hupper.polling', 'hupper.reloader', 'hupper.utils', 'hupper.watchdog', 'hupper.watchman', 'hupper.worker']
IMPORT_CHECK = r"(?<![\w.])(?:hupper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HUPPER_HELP = [
    "# hupper - مكتبة hupper للغة APL",
]

_HUPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hupper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HUPPER_CONSTS:
        return HUPPER_CONSTS[word]
    if word in HUPPER_FUNCS:
        return HUPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HUPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HUPPER_TOKEN.sub(_hupper_replace, text)
