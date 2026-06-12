/**
 * 智旅非遗 - Main JavaScript
 * Common navigation, chat, and utility functions
 */

function go(url) {
    window.location.href = url;
}

/* ==================== Chat Functions ==================== */
function handleChatKeypress(event) {
    if (event.key === 'Enter') {
        sendChat();
    }
}

async function sendChat() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    if (!message) return;

    const messagesDiv = document.getElementById('chatMessages');
    messagesDiv.innerHTML += '<div style="margin-bottom:10px;"><strong>我：</strong>' + message + '</div>';
    input.value = '';

    try {
        const response = await fetch('/api/ai/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });
        const data = await response.json();
        if (data.data && data.data.reply) {
            messagesDiv.innerHTML += '<div style="margin-bottom:10px;color:#1B6B4A;"><strong>AI：</strong>' + data.data.reply + '</div>';
        }
    } catch (e) {
        messagesDiv.innerHTML += '<div style="margin-bottom:10px;color:#D94040;"><strong>AI：</strong>抱歉，服务暂时不可用。</div>';
    }
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

/* ==================== Tab Initialization ==================== */
function initTabs(tabName) {
    document.querySelectorAll('.tab-item').forEach(function(tab) {
        tab.classList.remove('active');
    });
    var tabs = ['home', 'map', 'experience', 'mall', 'profile', 'ai'];
    var tabIndex = tabs.indexOf(tabName);
    if (tabIndex >= 0) {
        var items = document.querySelectorAll('.tab-item');
        if (items[tabIndex]) {
            items[tabIndex].classList.add('active');
        }
    }
}

function initCategoryTabs() {
    document.querySelectorAll('.filter-tab, .category-tab').forEach(function(tab) {
        tab.addEventListener('click', function() {
            var parent = this.parentElement;
            parent.querySelectorAll('.filter-tab, .category-tab').forEach(function(t) {
                t.classList.remove('active');
            });
            this.classList.add('active');
        });
    });
}

/* ==================== Settings Toggle ==================== */
function toggleSwitch(el) {
    var switchEl = el.querySelector('.settings-switch');
    if (switchEl) {
        switchEl.classList.toggle('active');
    }
}

/* ==================== Logout ==================== */
function handleLogout() {
    if (confirm('确定要退出登录吗？')) {
        window.location.href = '/login.html';
    }
}

/* ==================== Search ==================== */
function handleSearch(e) {
    var keyword;
    if (e && e.key && e.key !== 'Enter') return;
    if (e && e.target) {
        keyword = e.target.value.trim();
    } else {
        var input = document.querySelector('.search-input');
        if (input) keyword = input.value.trim();
    }
    if (keyword) {
        alert('搜索：' + keyword);
    }
}

/* ==================== Cart ==================== */
var cartCount = 0;
function addToCart(productId, name) {
    cartCount++;
    var cartBadge = document.getElementById('cartBadge');
    if (cartBadge) {
        cartBadge.textContent = cartCount;
        cartBadge.style.display = 'flex';
    }
    alert('已加入购物车：' + (name || '商品'));
}

/* ==================== Booking ==================== */
function bookExperience(expId, name) {
    if (confirm('确定要预约「' + (name || '此体验') + '」吗？\n\n预约成功后可在"我的订单"中查看。')) {
        alert('预约成功！\n\n订单已生成，请前往"我的订单"查看详情。');
    }
}

/* ==================== Favorites ==================== */
function toggleFavorite(id, type, el) {
    if (el) {
        el.classList.toggle('favorited');
        if (el.classList.contains('favorited')) {
            el.textContent = '⭐';
            alert('已收藏');
        } else {
            el.textContent = '☆';
            alert('已取消收藏');
        }
    }
}

/* ==================== Login ==================== */
var countdown = 0;
function sendCode() {
    if (countdown > 0) return;
    var phoneInput = document.getElementById('phone');
    var phone = phoneInput ? phoneInput.value : '';
    if (!phone) {
        alert('请输入手机号');
        return;
    }
    countdown = 60;
    var btn = document.getElementById('sendCodeBtn');
    if (!btn) return;
    btn.style.background = '#A89880';
    btn.style.color = '#fff';
    var timer = setInterval(function() {
        countdown--;
        if (countdown <= 0) {
            btn.textContent = '获取验证码';
            btn.style.background = '';
            btn.style.color = '';
            clearInterval(timer);
        } else {
            btn.textContent = countdown + 's后重发';
        }
    }, 1000);
    alert('验证码已发送（测试环境：输入任意6位数字即可）');
}

function handleLogin() {
    var phone = document.getElementById('phone').value;
    var code = document.getElementById('code').value;
    if (!phone) { alert('请输入手机号'); return; }
    if (!code) { alert('请输入验证码'); return; }
    alert('登录成功！欢迎回来。');
    window.location.href = '/index.html';
}

/* ==================== Voice Input ==================== */
var isRecording = false;
function toggleVoice() {
    var btn = document.getElementById('voiceBtn');
    if (!btn) return;
    isRecording = !isRecording;
    if (isRecording) {
        btn.classList.add('recording');
        btn.innerHTML = '<i class="fas fa-stop"></i>';
        if (typeof webkitSpeechRecognition !== 'undefined' || typeof SpeechRecognition !== 'undefined') {
            var SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            var recognition = new SpeechRecognition();
            recognition.lang = 'zh-CN';
            recognition.interimResults = false;
            recognition.onresult = function(event) {
                var input = document.getElementById('chatInput');
                if (input) {
                    input.value = event.results[0][0].transcript;
                }
                toggleVoice();
            };
            recognition.onerror = function() {
                toggleVoice();
                alert('语音识别失败，请检查麦克风权限');
            };
            recognition.start();
        } else {
            setTimeout(function() {
                toggleVoice();
                alert('您的浏览器不支持语音识别，请使用Chrome浏览器');
            }, 1500);
        }
    } else {
        btn.classList.remove('recording');
        btn.innerHTML = '<i class="fas fa-microphone"></i>';
    }
}

/* ==================== AR Functions ==================== */
function chooseMarker() {
    alert('请选择要识别的非遗标记物（柳编、虎头帽、剪纸、面塑）');
}
function startAR() {
    alert('正在启动AR体验...\n\n温馨提示：演示版本，实际AR功能需在移动端浏览器或小程序中运行。\n\n支持的设备要求：\n- iOS 12+ Safari\n- Android 8+ Chrome\n- 需摄像头权限');
}

/* ==================== Settings Page Specific ==================== */
function initSettingsSwitches() {
    document.querySelectorAll('.settings-switch').forEach(function(sw) {
        sw.addEventListener('click', function(e) {
            e.stopPropagation();
            this.classList.toggle('active');
        });
    });
}

/* ==================== API Helpers ==================== */
async function apiGet(url) {
    try {
        var response = await fetch(url);
        return await response.json();
    } catch (e) {
        console.error('API Error:', e);
        return { code: -1, message: 'Network error' };
    }
}

async function apiPost(url, data) {
    try {
        var response = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return await response.json();
    } catch (e) {
        console.error('API Error:', e);
        return { code: -1, message: 'Network error' };
    }
}

/* ==================== Page Init ==================== */
document.addEventListener('DOMContentLoaded', function() {
    initSettingsSwitches();
    initCategoryTabs();
});
