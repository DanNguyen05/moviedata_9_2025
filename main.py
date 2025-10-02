from ETL.extract import extract_data
from ETL.transform import transform_data
from ETL.load import load_data

if __name__ == "__main__":
    # Đường dẫn đến các file dữ liệu.
    # Các file này nằm trong thư mục 'data/'
    imdb_file = 'data/movie_metadata.csv'
    box_office_file = 'data/box_office_data.csv'

    print("--- Bắt đầu quy trình ETL ---")

    # Bước E (Extract): Lấy dữ liệu
    df_imdb, df_box_office = extract_data(imdb_file, box_office_file)

    # Kiểm tra xem dữ liệu có được tải thành công không
    if df_imdb is None or df_box_office is None:
        print("Quá trình ETL bị dừng do lỗi lấy dữ liệu.")
    else:
        # Bước T (Transform): Xử lý dữ liệu
        df_final = transform_data(df_imdb, df_box_office)

        # Bước L (Load): Trực quan hóa kết quả
        load_data(df_final)

    print("--- Quy trình ETL hoàn tất ---")