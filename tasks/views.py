from django.shortcuts import render, redirect,get_object_or_404
from .models import Task
from .utils import send_telegram_message
from django.contrib import messages
from django.utils import timezone

def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    context = {
        'tasks': tasks,
        'total': tasks.count(),
        'completed': tasks.filter(is_completed=True).count(),
        'pending': tasks.filter(is_completed=False).count(),
    }
    return render(request, 'tasks/task_list.html', context)
def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        priority = request.POST.get("priority")
        task = Task.objects.create(title=title, description=description, priority=priority)
        
        return redirect("task_list")
    return render(request, "tasks/add_task.html")

# دالة إكمال المهمة
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = True # تأكد أنك أضفت هذا الحقل في الـ Model أو استخدم حقل موجود
    task.save()
    return redirect('task_list')

# دالة حذف المهمة
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task_list')

def send_report(request):
    pending_tasks = Task.objects.filter(is_completed=False).order_by('priority')
    now = timezone.now().strftime('%Y-%m-%d | %H:%M')
    
    if pending_tasks.exists():
        # البداية: هيدر احترافي
        report_msg = f"📋 <b>تـقـريـر الـمـهـام الـتـقـنـيـة</b>\n"
        report_msg += f"📅 التاريخ: <code>{now}</code>\n"
        report_msg += f"" + "ـ" * 20 + "\n\n" # خط فاصل جمالي

        # المحتوى: ترتيب المهام حسب الأولوية
        for i, task in enumerate(pending_tasks, 1):
          
            priority_icon = {"H": "🔴 عاجل", "M": "🟡 متوسط", "L": "🟢 عادي"}.get(task.priority, "⚪")
            report_msg += f"{i}.<b>{task.title}</b>\n"
            report_msg += f"   └ الأولوية: {priority_icon}\n"
            if task.description:
                report_msg += f" 📝 <i>{task.description[:40]}...</i>\n"
            report_msg += "\n"

        # النهاية: إحصائيات سريعة
        report_msg += "—" * 15 + "\n"
        report_msg += f"✅ إجمالي المهام المعلقة: <b>{pending_tasks.count()}</b>\n"
        report_msg += f"🚀 حالة النظام: <b>مستقر</b>"
    else:
        report_msg = "✨ <b>تقرير النظام</b>\n\n🎉 مذهل! لا توجد مهام معلقة حالياً. جميع الأنظمة تعمل بكفاءة."

    send_telegram_message(report_msg)
    messages.success(request, "تم إرسال التقرير المنسق إلى تليجرام! 📱")
    return redirect('task_list')