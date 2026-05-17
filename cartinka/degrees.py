import os
import time
from PIL import Image
from multiprocessing import Pool

def create_test_images(count=10):
    print(f"Создаю {count} тестовых картинок...")
    for i in range(count):
        img = Image.new('RGB', (1000, 1000), color=(i*20, 100, 150))
        img.save(f"img_{i}.jpg")
    print("Готово!\n")


def process_image(filename):
    try:
        img = Image.open(filename)

        img = img.rotate(-90, expand=True)
        
        img = img.resize((800, 600), Image.LANCZOS)

        img = img.convert('L')
        
        if not os.path.exists('processed'):
            os.makedirs('processed')
        new_name = "out_" + filename
        img.save(os.path.join('processed', new_name))
        
    except Exception as e:
        print(f"Ошибка при обработке {filename}: {e}")

def run_sequential(files):
    print("Запускаю последовательную обработку...")
    start_time = time.time()
    
    for f in files:
        process_image(f)
        
    end_time = time.time()
    return end_time - start_time

def run_parallel(files):
    print("Запускаю параллельную обработку (multiprocessing)...")
    start_time = time.time()
    
    with Pool() as pool:
        pool.map(process_image, files)
        
    end_time = time.time()
    return end_time - start_time

if __name__ == "__main__":
    create_test_images(20)
    all_files = [f for f in os.listdir('.') if f.endswith('.jpg') and not f.startswith('out_')]
    
    time_seq = run_sequential(all_files)
    print(f"Время последовательной обработки: {time_seq:.4f} сек.\n")
    time_par = run_parallel(all_files)
    print(f"Время параллельной обработки: {time_par:.4f} сек.\n")
    print(f"Разница: в {time_seq/time_par:.2f} раз быстрее (или медленнее)")