import pathlib

import altair as alt
import pandas as pd
import streamlit as st


def load_workbank_data():
    base_path = pathlib.Path(__file__).resolve().parent
    data = {}
    try:
        data["worker_metadata"] = pd.read_csv(base_path / "domain_worker_metadata.csv")
    except FileNotFoundError:
        data["worker_metadata"] = None
    try:
        data["task_metadata"] = pd.read_csv(base_path / "task_statement_with_metadata.csv")
    except FileNotFoundError:
        data["task_metadata"] = None
    return data


def render_introduction():
    st.title("Phân tích và Khuyến nghị Ứng dụng AI Agent trong Khoa học Máy tính")
    st.markdown(
        """
        Ứng dụng AI Agent trong khoa học máy tính không chỉ giúp tự động hoá các nhiệm vụ kỹ thuật mà còn
        mở rộng khả năng nghiên cứu, phát triển phần mềm, và xây dựng hệ thống thông minh.
        """
    )


def render_use_cases():
    st.header("1. Vai trò AI Agent trong Khoa học Máy tính")
    st.markdown(
        """
        - Hỗ trợ phân tích tài liệu nghiên cứu, tổng hợp ý tưởng và đề xuất hướng nghiên cứu.
        - Tự động hoá kiểm thử, review mã nguồn, và tìm kiếm lỗi bảo mật.
        - Hỗ trợ thiết kế kiến trúc phần mềm, phân tích hiệu năng, và tối ưu tham số.
        - Tích hợp vào quy trình CI/CD để tự động hóa deployment và giám sát.
        """
    )

    st.subheader("Các nhiệm vụ tiêu biểu")
    st.markdown(
        """
        - Tổng hợp báo cáo kỹ thuật từ kho dữ liệu giấy tờ và code.
        - Xây dựng trợ lý lập trình hỗ trợ viết code, giải thích thuật toán và kiểm thử.
        - Tự động hoá phân loại nhiệm vụ, đánh giá mức độ ưu tiên và tạo issue.
        - Tạo dashboard phân tích dữ liệu từ tập dữ liệu domain-specific như Workbank.
        """
    )


def render_toolchain():
    st.header("2. Kết quả và Công cụ đề xuất")
    st.subheader("GitHub")
    st.markdown(
        """
        - Quản lý mã nguồn, lịch sử thay đổi, và issue.
        - Dùng GitHub Actions để chạy agent kiểm thử tự động, kiểm tra chất lượng mã, và cập nhật báo cáo.
        - Lưu trữ và chia sẻ prototype, notebook Colab và ứng dụng Streamlit.
        """
    )

    st.subheader("Workbank")
    st.markdown(
        """
        - Dùng dữ liệu Workbank để minh hoạ cách agent có thể phân tích nhiệm vụ và thái độ người dùng với AI.
        - Sử dụng dữ liệu domain-specific để huấn luyện hoặc đánh giá agent trong bối cảnh công nghiệp.
        - Biến dữ liệu Workbank thành công cụ nghiên cứu để đề xuất các điểm tiếp cận AI phù hợp.
        """
    )

    st.subheader("Colab")
    st.markdown(
        """
        - Dùng Google Colab để phát triển prototype nhanh, thử nghiệm mô hình và chia sẻ với đồng nghiệp.
        - Chạy các thí nghiệm và lập báo cáo ban đầu trước khi triển khai trên môi trường sản xuất.
        """
    )

    st.subheader("Streamlit")
    st.markdown(
        """
        - Xây dựng dashboard tương tác để hiển thị kết quả phân tích, phép đánh giá và đề xuất.
        - Cung cấp giao diện demo cho người dùng kỹ thuật và quản lý.
        - Kết nối trực tiếp với dữ liệu và agent để kiểm thử tính khả thi.
        """
    )


def render_recommendations():
    st.header("3. Lộ trình triển khai đề xuất")
    st.markdown(
        """
        1. Xác định mục tiêu nghiên cứu hoặc dự án: kiểm thử tự động, review mã, chatbot hỗ trợ kỹ thuật, hoặc phân tích dữ liệu.
        2. Thu thập dữ liệu domain-specific và làm sạch dữ liệu, ví dụ dữ liệu trong `workbank`.
        3. Xây dựng prototype nhanh trên Colab để kiểm chứng ý tưởng.
        4. Triển khai demo bằng Streamlit, kết nối API agent nếu cần.
        5. Quản lý nguồn và vòng đời bằng GitHub.
        6. Tinh chỉnh theo kết quả đánh giá, mở rộng tích hợp với CI/CD và dashboard giám sát.
        """
    )


def render_workbank_data(data):
    st.header("4. Dữ liệu Workbank — ví dụ ứng dụng")
    if data["worker_metadata"] is not None:
        st.subheader("4.1. Dữ liệu thái độ và sử dụng AI của người lao động")
        st.write(data["worker_metadata"][[
            "Occupation (O*NET-SOC Title)",
            "LLM Familiarity",
            "LLM Use in Work",
            "LLM Usage by Type - Coding",
            "LLM Usage by Type - Analysis",
            "LLM Usage by Type - Communication",
        ]].head(10))
        st.markdown(
            """
            Dữ liệu này giúp minh hoạ cách một AI Agent có thể phân tích thái độ và thói quen sử dụng AI của nhân viên,
            từ đó cá nhân hoá đề xuất công cụ và quy trình chuyển đổi số.
            """
        )
    else:
        st.warning("Không tìm thấy file domain_worker_metadata.csv trong thư mục hiện tại.")

    if data["task_metadata"] is not None:
        st.subheader("4.2. Dữ liệu task và kỹ năng")
        st.write(data["task_metadata"].head(10))
        st.markdown(
            """
            Dữ liệu nhiệm vụ Workbank có thể được dùng để xác định những công việc nào phù hợp để tự động hoá bằng AI Agent,
            và hỗ trợ xây dựng bộ tiêu chí đánh giá hiệu quả.
            """
        )
    else:
        st.warning("Không tìm thấy file task_statement_with_metadata.csv trong thư mục hiện tại.")


def render_workbank_charts(worker_metadata):
    st.subheader("4.3. Biểu đồ phân tích dữ liệu AI")
    if worker_metadata is None:
        st.info("Không có dữ liệu để vẽ biểu đồ.")
        return

    if "LLM Familiarity" in worker_metadata.columns:
        st.markdown("**Mức độ quen thuộc với LLM**")
        familiarity_counts = worker_metadata["LLM Familiarity"].value_counts().rename_axis("LLM Familiarity").reset_index(name="Count")
        st.write(familiarity_counts)
        chart = alt.Chart(familiarity_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
            x=alt.X("LLM Familiarity:N", sort="-y", title="Mức độ"),
            y=alt.Y("Count:Q", title="Số lượng"),
            color=alt.Color("LLM Familiarity:N", scale=alt.Scale(scheme="viridis"), legend=None),
            tooltip=["LLM Familiarity", "Count"],
        ).properties(height=320)
        st.altair_chart(chart, use_container_width=True)

    if "LLM Usage by Type - Coding" in worker_metadata.columns:
        st.markdown("**Tần suất sử dụng LLM cho lập trình**")
        usage_counts = worker_metadata["LLM Usage by Type - Coding"].value_counts().rename_axis("Usage").reset_index(name="Count")
        st.write(usage_counts)
        chart = alt.Chart(usage_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
            x=alt.X("Usage:N", sort="-y", title="Tần suất"),
            y=alt.Y("Count:Q", title="Số lượng"),
            color=alt.Color("Usage:N", scale=alt.Scale(scheme="plasma"), legend=None),
            tooltip=["Usage", "Count"],
        ).properties(height=320)
        st.altair_chart(chart, use_container_width=True)

    if "LLM Usage by Type - Analysis" in worker_metadata.columns:
        st.markdown("**Tần suất sử dụng LLM cho phân tích**")
        analysis_counts = worker_metadata["LLM Usage by Type - Analysis"].value_counts().rename_axis("Usage").reset_index(name="Count")
        st.write(analysis_counts)
        chart = alt.Chart(analysis_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
            x=alt.X("Usage:N", sort="-y", title="Tần suất"),
            y=alt.Y("Count:Q", title="Số lượng"),
            color=alt.Color("Usage:N", scale=alt.Scale(scheme="magma"), legend=None),
            tooltip=["Usage", "Count"],
        ).properties(height=320)
        st.altair_chart(chart, use_container_width=True)


def render_sidebar_menu():
    menu_items = [
        "🏠 Tổng quan",
        "⚙️ Nhu cầu tự động hóa",
        "💻 Năng lực công nghệ",
        "💡 Gợi ý AI Agent",
        "📝 Phân tích nhiệm vụ",
        "📌 Kết luận",
    ]
    return st.sidebar.radio("Chọn nội dung:", menu_items, index=0)


def render_overview():
    st.title("Phân tích và Khuyến nghị Ứng dụng AI Agent trong Khoa học Máy tính")
    st.markdown(
        """
        AI Agent giúp tự động hoá các quy trình kỹ thuật, hỗ trợ nghiên cứu thuật toán, tối ưu hoá thiết kế hệ thống,
        và nâng cao khả năng ra quyết định cho đội ngũ kỹ thuật.
        """
    )
    st.info(
        "Dữ liệu Workbank được dùng để minh họa cách AI Agent có thể phân tích nhu cầu và hành vi người dùng trong môi trường công nghệ."
    )


def render_automation_needs(worker_metadata):
    st.header("Nhu cầu tự động hóa")
    st.markdown(
        """
        Trực quan hóa nhu cầu tự động hóa giúp xác định nhóm người dùng có mức độ sẵn sàng cao và nhiệm vụ phù hợp để triển khai AI Agent.
        """
    )
    if worker_metadata is None:
        st.warning("Không tìm thấy dữ liệu Workbank để phân tích.")
        return

    familiarity_counts = worker_metadata["LLM Familiarity"].value_counts().rename_axis("LLM Familiarity").reset_index(name="Count")
    coding_counts = worker_metadata["LLM Usage by Type - Coding"].value_counts().rename_axis("Usage").reset_index(name="Count")
    analysis_counts = worker_metadata["LLM Usage by Type - Analysis"].value_counts().rename_axis("Usage").reset_index(name="Count")

    st.subheader("Mức độ quen thuộc với LLM")
    st.write(familiarity_counts)
    chart = alt.Chart(familiarity_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
        x=alt.X("LLM Familiarity:N", sort="-y", title="Mức độ"),
        y=alt.Y("Count:Q", title="Số lượng"),
        color=alt.Color("LLM Familiarity:N", scale=alt.Scale(scheme="viridis"), legend=None),
        tooltip=["LLM Familiarity", "Count"],
    ).properties(height=320)
    st.altair_chart(chart, use_container_width=True)

    st.subheader("Tần suất sử dụng LLM cho lập trình")
    st.write(coding_counts)
    chart = alt.Chart(coding_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
        x=alt.X("Usage:N", sort="-y", title="Tần suất"),
        y=alt.Y("Count:Q", title="Số lượng"),
        color=alt.Color("Usage:N", scale=alt.Scale(scheme="plasma"), legend=None),
        tooltip=["Usage", "Count"],
    ).properties(height=320)
    st.altair_chart(chart, use_container_width=True)

    st.subheader("Tần suất sử dụng LLM cho phân tích")
    st.write(analysis_counts)
    chart = alt.Chart(analysis_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
        x=alt.X("Usage:N", sort="-y", title="Tần suất"),
        y=alt.Y("Count:Q", title="Số lượng"),
        color=alt.Color("Usage:N", scale=alt.Scale(scheme="magma"), legend=None),
        tooltip=["Usage", "Count"],
    ).properties(height=320)
    st.altair_chart(chart, use_container_width=True)


def render_tech_capability(worker_metadata):
    st.header("Năng lực công nghệ")
    st.markdown(
        """
        Đánh giá khả năng ứng dụng AI qua các loại công việc và năng lực công nghệ biểu thị trong dữ liệu.
        """
    )
    if worker_metadata is None:
        st.warning("Không có dữ liệu để hiển thị năng lực.")
        return

    system_counts = worker_metadata["LLM Usage by Type - System Design"].value_counts().rename_axis("Usage").reset_index(name="Count")
    data_processing_counts = worker_metadata["LLM Usage by Type - Data Processing"].value_counts().rename_axis("Usage").reset_index(name="Count")

    cols = st.columns(2)
    with cols[0]:
        st.subheader("LLM cho hệ thống")
        st.write(system_counts)
        chart = alt.Chart(system_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
            x=alt.X("Usage:N", sort="-y", title="Tần suất"),
            y=alt.Y("Count:Q", title="Số lượng"),
            color=alt.Color("Usage:N", scale=alt.Scale(scheme="cividis"), legend=None),
            tooltip=["Usage", "Count"],
        ).properties(height=300)
        st.altair_chart(chart, use_container_width=True)

    with cols[1]:
        st.subheader("LLM cho xử lý dữ liệu")
        st.write(data_processing_counts)
        chart = alt.Chart(data_processing_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
            x=alt.X("Usage:N", sort="-y", title="Tần suất"),
            y=alt.Y("Count:Q", title="Số lượng"),
            color=alt.Color("Usage:N", scale=alt.Scale(scheme="inferno"), legend=None),
            tooltip=["Usage", "Count"],
        ).properties(height=300)
        st.altair_chart(chart, use_container_width=True)

    st.markdown("---")
    occupation_counts = worker_metadata["Occupation (O*NET-SOC Title)"].value_counts().head(10).reset_index()
    occupation_counts.columns = ["Occupation", "Count"]
    st.subheader("Top 10 nghề nghiệp trong dữ liệu")
    st.write(occupation_counts)
    chart = alt.Chart(occupation_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
        x=alt.X("Occupation:N", sort="-y", title="Nghề nghiệp"),
        y=alt.Y("Count:Q", title="Số lượng"),
        color=alt.Color("Occupation:N", scale=alt.Scale(scheme="tableau20"), legend=None),
        tooltip=["Occupation", "Count"],
    ).properties(height=350)
    st.altair_chart(chart, use_container_width=True)


def render_agent_suggestions():
    st.header("Gợi ý AI Agent")
    st.markdown(
        """
        - Xây dựng agent hỗ trợ tự động hoá các nhiệm vụ lặp lại như review mã, tạo báo cáo và phân tích dữ liệu.
        - Tích hợp AI Agent vào GitHub và CI/CD để tự động kiểm thử, đánh giá và phát hành.
        - Dùng AI Agent như trợ lý nghiên cứu: tìm kiếm tài liệu, tóm tắt papers và đề xuất thuật toán.
        """
    )


def render_task_analysis(task_metadata):
    st.header("Phân tích nhiệm vụ")
    st.markdown(
        """
        Dữ liệu task Workbank giúp xác định nhiệm vụ phù hợp để tự động hoá,
        đồng thời đánh giá mức độ quan trọng và tần suất thực hiện.
        """
    )
    if task_metadata is None:
        st.warning("Không có dữ liệu để phân tích nhiệm vụ.")
        return

    st.subheader("Các nhiệm vụ mẫu")
    st.write(task_metadata[["Occupation (O*NET-SOC Title)", "Task", "Category", "Frequency", "Importance", "Relevance"]].head(10))

    category_counts = task_metadata["Category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Count"]
    st.subheader("Số lượng nhiệm vụ theo Category")
    st.write(category_counts)
    chart = alt.Chart(category_counts).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8).encode(
        x=alt.X("Category:N", sort="-y", title="Category"),
        y=alt.Y("Count:Q", title="Số lượng"),
        color=alt.Color("Category:N", scale=alt.Scale(scheme="set2"), legend=None),
        tooltip=["Category", "Count"],
    ).properties(height=350)
    st.altair_chart(chart, use_container_width=True)


def render_conclusion():
    st.header("Kết luận")
    st.markdown(
        """
        - AI Agent là công cụ hiệu quả trong khoa học máy tính khi dùng để tự động hóa quy trình, hỗ trợ nghiên cứu và tăng tốc phát triển.
        - GitHub, Workbank, Colab và Streamlit là bộ công cụ phù hợp cho prototype, triển khai và trình bày kết quả.
        - Tập trung vào dữ liệu thực tế và tiêu chí đánh giá sẽ giúp xác định hành trình chuyển đổi AI thành công.
        """
    )


def generate_markdown_report():
    report = """
# Phân tích và Khuyến nghị Ứng dụng AI Agent trong Khoa học Máy tính

## 1. Vai trò của AI Agent
- Hỗ trợ phân tích tài liệu, tổng hợp kiến thức và đề xuất hướng nghiên cứu.
- Tự động hoá kiểm thử mã, review và phát hiện lỗi.
- Hỗ trợ thiết kế kiến trúc hệ thống và tối ưu tham số.
- Giám sát quy trình CI/CD và tự động báo cáo.

## 2. Công cụ đề xuất
- GitHub: quản lý mã nguồn, issue, workflow, và chia sẻ kết quả.
- Workbank: dữ liệu domain-specific để huấn luyện, đánh giá và thử nghiệm.
- Colab: prototype nhanh, lập thử nghiệm, chia sẻ notebook.
- Streamlit: demo và dashboard tương tác.

## 3. Lộ trình triển khai
1. Xác định nhiệm vụ cụ thể.
2. Thu thập dữ liệu và làm sạch.
3. Prototyping bằng Colab.
4. Triển khai demo Streamlit.
5. Quản lý bằng GitHub và CI/CD.

## 4. Khuyến nghị
- Tập trung vào những nhiệm vụ có giá trị cao và có thể tự động hoá.
- Sử dụng Workbank để hiểu bối cảnh người dùng và dữ liệu thực tế.
- Đảm bảo có quy trình đánh giá rõ ràng: chất lượng, hiệu suất, và mức độ chấp nhận.
    """
    return report


def main():
    selected_page = render_sidebar_menu()
    data = load_workbank_data()

    if selected_page == "🏠 Tổng quan":
        render_overview()
    elif selected_page == "⚙️ Nhu cầu tự động hóa":
        render_automation_needs(data.get("worker_metadata"))
    elif selected_page == "💻 Năng lực công nghệ":
        render_tech_capability(data.get("worker_metadata"))
    elif selected_page == "💡 Gợi ý AI Agent":
        render_agent_suggestions()
    elif selected_page == "📝 Phân tích nhiệm vụ":
        render_task_analysis(data.get("task_metadata"))
    elif selected_page == "📌 Kết luận":
        render_conclusion()

    st.sidebar.header("Tải báo cáo")
    report_text = generate_markdown_report()
    st.sidebar.download_button(
        label="Tải báo cáo Markdown",
        data=report_text,
        file_name="ai_agent_analysis.md",
        mime="text/markdown",
    )

    st.sidebar.header("Chạy ứng dụng")
    st.sidebar.markdown(
        """
        1. Cài đặt: `pip install streamlit pandas`
        2. Chạy: `streamlit run app.py`
        3. Mở trình duyệt theo link hiển thị.
        """
    )


if __name__ == "__main__":
    main()
