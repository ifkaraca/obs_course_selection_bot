import time
import random
import winsound
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ================= AYARLAR =================
HEDEF_HOCA = "##"
DERS_ID = "##"  # data-ders-id
DERS_ADI = "##"
# ===========================================

def baslangic_bip():
    print("🔔 Program başlatıldı!")
    winsound.Beep(800, 300)
    time.sleep(0.1)
    winsound.Beep(1000, 300)

def tur_bip():
    # Her deneme turu başında kısa bip
    winsound.Beep(700, 150)

def alarm_cal_basari():
    print("\n!!!!!!! DERS ALINDI !!!!!!!")
    for _ in range(10):
        winsound.Beep(1200, 300)
        time.sleep(0.1)

def main():
    print("🛠️ BOT BAŞLATILIYOR...")
    baslangic_bip()

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.page_load_strategy = 'eager'

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 20)

    try:
        driver.get("https://obs.atauni.edu.tr/")

        print("\n" + "="*60)
        print("🛑 GİRİŞ YAP VE DERS ALMA EKRANINA GEL.")
        print(f"Hedef Ders: {DERS_ADI} | data-ders-id: {DERS_ID}")
        print("Hazır olunca ENTER'a bas.")
        print("="*60 + "\n")

        input("Hazır olduğunda ENTER'A BAS...")
        print("🚀 Başlıyoruz...")

        tekrar_sayisi = 0

        while True:
            tekrar_sayisi += 1
            print(f"\n🔄 Deneme: {tekrar_sayisi} | Saat: {time.strftime('%H:%M:%S')}")

            try:
                # 🔔 Refresh atmadan hemen önce bip
                # tur_bip()

                print("1. Sayfa yenileniyor...")
                driver.refresh()

                print("2. Checkbox aranıyor...")
                checkbox = wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, f'input[data-ders-id="{DERS_ID}"]')
                    )
                )
                print("   ✅ Checkbox bulundu.")

                # 🔍 Sadece checkbox durumuna bak
                if checkbox.is_selected():
                    print(f"🎯 {DERS_ADI} checkbox doldu, işlem bitti.")
                    alarm_cal_basari()
                    break
                else:
                    print(f"⏳ {DERS_ADI} checkbox dolmadı, işleme devam ediliyor...")

                print("3. Checkbox'a tıklama deneniyor...")
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", checkbox)
                time.sleep(0.5)

                try:
                    checkbox.click()
                    print("   👉 Checkbox tıklandı.")
                except:
                    print("   ⚠️ Normal click olmadı, JS ile işaretleniyor...")
                    driver.execute_script("arguments[0].checked = true;", checkbox)
                    driver.execute_script("arguments[0].dispatchEvent(new Event('change', {bubbles: true}));")
                    print("   👉 JS ile işaretlendi.")

                print("4. Modal kontrol ediliyor...")
                modal_xpath = f"//div[contains(@id, 'modal_{DERS_ID}')]"
                wait.until(EC.visibility_of_element_located((By.XPATH, modal_xpath)))
                print("   🔓 Liste açıldı.")

                time.sleep(0.5)
                hoca_xpath = f"{modal_xpath}//tr[contains(., '{HEDEF_HOCA}')]//input[@type='checkbox']"

                try:
                    hoca_checkbox = wait.until(EC.presence_of_element_located((By.XPATH, hoca_xpath)))
                    if not hoca_checkbox.is_selected():
                        hoca_checkbox.click()
                        print(f"   ✅ {HEDEF_HOCA} seçildi.")
                except:
                    print("   ⚠️ Hoca checkbox bulunamadı veya seçilemedi.")

                print("5. Tamam butonuna basılıyor...")
                tamam_btn = wait.until(
                    EC.element_to_be_clickable((By.ID, f"btn_modal_tamam_{DERS_ID}"))
                )
                driver.execute_script("arguments[0].click();", tamam_btn)
                print("   🔥 'Tamam' butonuna basıldı.")

                time.sleep(2)

            except Exception as e:
                print(f"⚠️ Hata: {e}")

            bekleme = random.randint(90, 160)
            print(f"⏳ {bekleme} sn bekle...")
            time.sleep(bekleme)

    except KeyboardInterrupt:
        print("\n⛔ Durduruldu.")

if __name__ == "__main__":
    main()
