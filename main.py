# import sys
# import traceback
#
# def exception_hook(exctype, value, tb):
#     traceback.print_exception(exctype, value, tb)
#
# sys.excepthook = exception_hook
import sys

from PyQt5.QtWidgets import (
    QApplication
)

from ui.main_window import (
    MainWindow
)

app = QApplication(sys.argv)

window = MainWindow()

window.show()

sys.exit(app.exec_())




####CHON LAI DATE FROM VÀ DATE TO MA KHONG CHON LAI NGAY MA AN APPLY THI BI TAT APP (TRUONG HOP CHON FULL CAC BO LOC VÀ CHUA CHON TÍCH VÀO MÃ LỖI NÀO ĐANG THEO DOI LÚC BỊ LÚC KHÔNG), THAY DOI KHOANG NGAY XONG CHỌN LẠI NGÀY THÌ KHÔNG BỊ
######KHI CÓ MỘT LỖI CÓ QUÁ NHIỀU THÌ CỘT PPM KHÔNG TỰ CHIA LẠI ĐƯỢC BƯỚC (ĐANG MẶC ĐỊNH 2000)Ở CÁC BIEU DO CHO 4 HANDLER

#####KHI CHON LAI DATE FROM VÀ DATE TO MA KHONG CHON LAI NGAY MA AN APPLY THI BI TAT APP (DOI VOI TRUONG HOP CHON RAT NHIEU MA LOI VÀ FULL CÁC BỘ LOC, CHỌN ÍT MÃ LỖI LẠI KHÔNG DÍNH)
#####