import pandas as pd


def transform_data(df_imdb, df_box_office):
    """
    Làm sạch, xử lý và nối các DataFrame.
    """
    print("Đang xử lý dữ liệu...")

    # Đổi tên cột
    df_imdb.columns = ['tên phim', 'điểm', 'rating', 'số lượt đánh giá']
    df_box_office.columns = ['tên phim', 'doanh thu']

    # Xử lý giá trị thiếu
    df_imdb = df_imdb.dropna()
    df_box_office = df_box_office.dropna()

    # Chuẩn hóa tên phim (strip khoảng trắng)
    df_imdb['tên phim'] = df_imdb['tên phim'].astype(str).str.strip()
    df_box_office['tên phim'] = df_box_office['tên phim'].astype(str).str.strip()

    # Trích xuất năm phát hành
    df_imdb['năm'] = df_imdb['tên phim'].str.extract(r'\((\d{4})\)').astype(float)
    df_imdb['tên phim'] = df_imdb['tên phim'].str.replace(r'\((\d{4})\)', '', regex=True).str.strip()

    # Chuyển kiểu dữ liệu số
    df_imdb['điểm'] = pd.to_numeric(df_imdb['điểm'], errors='coerce')
    df_imdb['rating'] = pd.to_numeric(df_imdb['rating'], errors='coerce')
    df_imdb['số lượt đánh giá'] = pd.to_numeric(df_imdb['số lượt đánh giá'], errors='coerce')
    df_box_office['doanh thu'] = pd.to_numeric(df_box_office['doanh thu'], errors='coerce')

    # Nối hai DataFrame lại
    df_final = pd.merge(df_imdb, df_box_office, on='tên phim', how='left')

    # Loại bỏ các dòng không đủ dữ liệu để vẽ
    df_final = df_final.dropna(subset=['điểm', 'doanh thu', 'năm'])

    print("Xử lý dữ liệu hoàn tất.")
    return df_final