# Trong file ETL/extract.py

import pandas as pd

def extract_data(imdb_path, box_office_path):
    """
    Tải dữ liệu từ các file CSV.
    """
    print("Đang lấy dữ liệu từ các file...")
    try:
        df_imdb = pd.read_csv(imdb_path, encoding='utf-8-sig')
        df_box_office = pd.read_csv(box_office_path, encoding='utf-8-sig')
        print("Lấy dữ liệu thành công.")
        return df_imdb, df_box_office
    except FileNotFoundError as e:
        print(f"Lỗi: Không tìm thấy file dữ liệu: {e}")
        return None, None
    except UnicodeDecodeError as e:
        print(f"Lỗi: Không đọc được file do vấn đề mã hóa (encoding). Hãy lưu file CSV ở dạng UTF-8. Chi tiết: {e}")
        return None, None

# Đoạn mã mới cần thêm vào
if __name__ == "__main__":
    # Thay thế 'path/to/your/imdb.csv' và 'path/to/your/box_office.csv'
    # bằng đường dẫn thực tế đến các file của bạn
    imdb_file = "data/imdb_movies.csv" 
    box_office_file = "data/box_office.csv"

    # Gọi hàm để thực thi
    df_imdb, df_box_office = extract_data(imdb_file, box_office_file)

    # Bạn có thể in một vài dòng đầu tiên để kiểm tra
    if df_imdb is not None:
        print("\nMột vài dòng đầu của IMDb:")
        print(df_imdb.head())
    
    if df_box_office is not None:
        print("\nMột vài dòng đầu của Box Office:")
        print(df_box_office.head())