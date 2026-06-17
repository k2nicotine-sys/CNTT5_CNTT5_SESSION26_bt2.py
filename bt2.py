# Polymorphism:
# hero.use_ultimate() tự gọi đúng hàm của từng lớp con.

# Lỗi:
# Assassin không override use_ultimate()
# nên vẫn tạo được đối tượng nhưng sẽ lỗi khi gọi hero.use_ultimate().

# Lỗi phát sinh:
# NotImplementedError tại thời điểm giao tranh.

# Dùng ABC + @abstractmethod:
# Nếu Assassin không cài đặt use_ultimate()
# sẽ lỗi ngay khi tạo Assassin().

# Fail Fast:
# Báo lỗi lúc loading/khởi tạo thay vì đang chơi mới crash.

# Cách sửa:
# - Hero kế thừa ABC.
# - Gắn @abstractmethod cho use_ultimate().
# - Đổi stealth_kill() thành use_ultimate().
from abc import ABC, abstractmethod


class Hero:
    @abstractmethod
    def use_ultimate(self):
        raise NotImplementedError("Lớp con bắt buộc phải có chiêu cuối use_ultimate!")


class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [Mage(), Assassin()]

print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("--- GIAO TRANH TỔNG BẮT ĐẦU ---")

for hero in team_heroes:
    hero.use_ultimate()