from django.shortcuts import render
from django.views.generic import CreateView,TemplateView
#forms.pyの CustomUserCreationForm クラスを持ってくる
from .forms import CustomUserCreationForm
#フォームの更新が成功した時の
#リダイレクト先 = reverse_lazy
from django.urls import reverse_lazy
from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import render, redirect

# Create your views here.
#サインアップページ
#ユーザーアカウント準備
class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "signup.html"
    success_url = reverse_lazy('accounts:signup_success')

    def form_valid(self, form):
        user = form.save()
        self.object = user
        return super().form_valid(form)
    
class SignUpSuccessView(TemplateView):
    template_name = "signup_success.html"

def start_view(request):
    return render(request, 'start.html')

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        subject = f'お問い合わせ：{name}様より'
        full_message = f'送信者: {name}\nメール: {email}\n\nメッセージ:\n{message}'
        from_email = 'utm2577249@stu.o-hara.ac.jp'
        recipient_list = ['utm2577249@stu.o-hara.ac.jp']

        try:
            send_mail(subject, full_message, from_email, recipient_list)
            messages.success(request, 'お問い合わせ内容を送信しました。')
            return redirect('contact')
        except Exception as e:
            messages.error(request, f'送信に失敗しました: {e}')

    return render(request, 'contact.html')