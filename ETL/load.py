import matplotlib.pyplot as plt
import seaborn as sns
import os


def load_data(df):
    """
    Tạo và hiển thị các biểu đồ.
    """
    print("Đang tạo biểu đồ...")
    plt.style.use('ggplot')

    output_dir = os.path.join('data', 'plots')
    os.makedirs(output_dir, exist_ok=True)

    # Biểu đồ 1: Mối quan hệ giữa điểm đánh giá và doanh thu
    plt.figure(figsize=(12, 6))
    sns.scatterplot(x='doanh thu', y='điểm', data=df, hue='năm', palette='viridis')
    plt.title('Mối Quan Hệ Giữa Điểm Đánh Giá và Doanh Thu')
    plt.xlabel('Doanh thu (USD)')
    plt.ylabel('Điểm đánh giá')
    plt.tight_layout()
    plt.show()

    # Biểu đồ 2: Top 10 phim có doanh thu cao nhất
    top_10_grossing = df.sort_values(by='doanh thu', ascending=False).head(10)
    plt.figure(figsize=(12, 6))
    sns.barplot(x='doanh thu', y='tên phim', data=top_10_grossing, color=sns.color_palette('rocket')[3])
    plt.title('Top 10 Phim Có Doanh Thu Cao Nhất')
    plt.xlabel('Doanh thu (USD)')
    plt.ylabel('Tên phim')
    plt.tight_layout()
    plt.show()

    print(f"Trực quan hóa hoàn tất. Đã hiển thị biểu đồ.")