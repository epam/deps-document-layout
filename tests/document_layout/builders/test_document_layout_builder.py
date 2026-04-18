from deps_document_layout.model import DocumentLayoutBuilder


def test_document_layout_builder(pages, groups):
    id_ = "id"
    tenant_id = "tenant_id"

    document_layout_builder = DocumentLayoutBuilder().with_id(id_).with_tenant_id(tenant_id)

    for page in pages:
        document_layout_builder = (
            document_layout_builder.with_page()
            .with_id(page.id())
            .with_page_number(page.page_number)
            .with_parsing_type(page.parsing_type)
            .with_dimension(width=page.dimension.width, height=page.dimension.height, unit=page.dimension.unit)
            .with_file_path(page.file_path)
            .with_transformations()
            .with_thresholding(
                low_value=page.transformations.thresholding.low_value,
                high_value=page.transformations.thresholding.high_value,
                flag=page.transformations.thresholding.flag,
            )
            .with_blurring(kernel=page.transformations.blurring.kernel, sigma=page.transformations.blurring.sigma)
            .with_orientation(page.transformations.orientation)
            .with_angle(page.transformations.angle)
        )

        if page.transformations.grayscaling:
            document_layout_builder = document_layout_builder.with_grayscaling()

        for language in page.languages:
            document_layout_builder = document_layout_builder.with_language(
                language_code=language.language_code, confidence=language.confidence
            )

        document_layout_builder = document_layout_builder.with_group("Images")
        for image in page.images:
            document_layout_builder = (
                document_layout_builder.with_element()
                .with_image()
                .with_id(image.id())
                .with_title(image.title)
                .with_file_path(image.file_path)
                .with_polygon(image.polygon)
                .with_description(image.description)
            )
        document_layout_builder = document_layout_builder.with_group("Key Value Pairs")
        for key_value_pair in page.key_value_pairs:
            document_layout_builder = (
                document_layout_builder.with_element()
                .with_key_value_pair()
                .with_id(key_value_pair.id())
                .with_confidence(key_value_pair.confidence)
                .with_key()
                .with_content(key_value_pair.key.content)
                .with_polygon(key_value_pair.key.polygon)
                .with_value()
                .with_content(key_value_pair.value.content)
                .with_polygon(key_value_pair.value.polygon)
            )
        document_layout_builder = document_layout_builder.with_group("Tables")
        for table in page.tables:
            document_layout_builder = (
                document_layout_builder.with_element()
                .with_table()
                .with_id(table.id())
                .with_confidence(table.confidence)
                .with_column_count(table.column_count)
                .with_row_count(table.row_count)
                .with_polygon(table.polygon)
            )

            for cell in table.cells:
                document_layout_builder = (
                    document_layout_builder.with_cell()
                    .with_content(cell.content)
                    .with_column_index(cell.column_index)
                    .with_column_span(cell.column_span)
                    .with_row_index(cell.row_index)
                    .with_row_span(cell.row_span)
                    .with_polygon(cell.polygon)
                    .with_kind(cell.kind)
                )
        document_layout_builder = document_layout_builder.with_group("Paragraphs")
        for paragraph in page.paragraphs:
            document_layout_builder = (
                document_layout_builder.with_element()
                .with_paragraph()
                .with_id(paragraph.id())
                .with_content(paragraph.content)
                .with_confidence(paragraph.confidence)
                .with_role(paragraph.role)
                .with_polygon(paragraph.polygon)
            )

            for line in paragraph.lines:
                document_layout_builder = (
                    document_layout_builder.with_line()
                    .with_content(line.content)
                    .with_confidence(line.confidence)
                    .with_polygon(line.polygon)
                )

                for word in line.words:
                    document_layout_builder = (
                        document_layout_builder.with_word()
                        .with_content(word.content)
                        .with_confidence(word.confidence)
                        .with_polygon(word.polygon)
                        .with_style(
                            background_color=word.style.background_color,
                            color=word.style.color,
                            bold=word.style.bold,
                            italic=word.style.italic,
                            handwritten=word.style.handwritten,
                            font_type=word.style.font_type,
                            font_size=word.style.font_size,
                            underlined=word.style.underlined,
                            strikeout=word.style.strikeout,
                            subscript=word.style.subscript,
                            superscript=word.style.superscript,
                            smallcaps=word.style.smallcaps,
                        )
                    )

                for selection_mark in line.selection_marks:
                    document_layout_builder = (
                        document_layout_builder.with_selection_mark()
                        .with_state(selection_mark.state)
                        .with_confidence(selection_mark.confidence)
                        .with_polygon(selection_mark.polygon)
                    )

                for barcode in line.barcodes:
                    document_layout_builder = (
                        document_layout_builder.with_barcode()
                        .with_value(barcode.value)
                        .with_kind(barcode.kind)
                        .with_confidence(barcode.confidence)
                        .with_polygon(barcode.polygon)
                    )

                for formula in line.formulas:
                    document_layout_builder = (
                        document_layout_builder.with_formula()
                        .with_value(formula.value)
                        .with_kind(formula.kind)
                        .with_confidence(formula.confidence)
                        .with_polygon(formula.polygon)
                    )

                for signature in line.signatures:
                    document_layout_builder = (
                        document_layout_builder.with_signature()
                        .with_value(signature.value)
                        .with_confidence(signature.confidence)
                        .with_polygon(signature.polygon)
                    )
    document_layout = document_layout_builder.build()

    assert document_layout.id() == id_
    assert document_layout.tenant_id() == tenant_id
    assert len(document_layout.pages) == len(pages)
    for document_layout_page, page in zip(document_layout.pages, pages):
        assert page.id == document_layout_page.id
        assert page.page_number == document_layout_page.page_number
        assert page.parsing_type == document_layout_page.parsing_type
        assert page.dimension == document_layout_page.dimension
        assert page.languages == document_layout_page.languages
        assert page.file_path == document_layout_page.file_path
        assert page.transformations == document_layout_page.transformations
        assert page.images == document_layout_page.images
        assert page.paragraphs == document_layout_page.paragraphs
        assert page.tables == document_layout_page.tables
        assert page.key_value_pairs == document_layout_page.key_value_pairs
        expected_groups = sorted(document_layout_page.groups, key=lambda x: x.name)
        groups = sorted(page.groups, key=lambda x: x.name)
        for group, expected_group in zip(groups, expected_groups):
            assert group.name == expected_group.name
            assert group.members == expected_group.members
