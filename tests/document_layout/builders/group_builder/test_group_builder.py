def add_image(builder, image):
    return (
        builder.with_image()
        .with_id(image.id())
        .with_title(image.title)
        .with_file_path(image.file_path)
        .with_polygon(image.polygon)
        .with_description(image.description)
    )


def test_group_builder__no_groups__groups_is_empty(page_builder, images):
    for image in images:
        page_builder = add_image(page_builder, image)
    page = page_builder.build()
    assert page.groups == tuple()
    assert page.images == images


def test_group_builder__all_elements_in_group__valid_group(page_builder, images, group_name):
    page_builder = page_builder.with_group(group_name)
    for image in images:
        page_builder = add_image(page_builder.with_element(), image)
    page = page_builder.build()
    assert len(page.groups) == 1
    group = page.groups[0]
    assert group.name == group_name
    assert group.members == frozenset(i.id for i in images)
    assert page.images == images


def test_group_builder__several_groups__valid_groups(page_builder, half_split_images, group_name, group_name2):
    first_group_images, second_group_images = half_split_images
    page_builder = page_builder.with_group(group_name)
    for image in first_group_images:
        page_builder = add_image(page_builder.with_element(), image)

    page_builder = page_builder.with_group(group_name2)
    for image in second_group_images:
        page_builder = add_image(page_builder.with_element(), image)
    page = page_builder.build()
    assert len(page.groups) == 2
    first_group, second_group = page.groups

    assert first_group.name == group_name
    assert second_group.name == group_name2
    assert first_group.members == frozenset(i.id for i in first_group_images)
    assert second_group.members == frozenset(i.id for i in second_group_images)
    assert page.images == tuple([*half_split_images[0], *half_split_images[1]])


def test_group_builder__2_groups_with_not_grouped_element_between__valid_groups(
    page_builder, images, first_page_id, second_page_id, group_name, group_name2
):
    group1_image, no_group_image, group2_image = images[:3]

    page_builder = page_builder.with_group(group_name)
    # group 1
    page_builder = add_image(page_builder.with_element(), group1_image)
    # no group
    page_builder = add_image(page_builder, no_group_image)
    # group 2
    page_builder = page_builder.with_group(group_name2)
    page_builder = add_image(page_builder.with_element(), group2_image)
    page = page_builder.build()

    assert len(page.groups) == 2
    first_group, second_group = page.groups
    assert first_group.name == group_name
    assert second_group.name == group_name2
    assert first_group.members == frozenset({group1_image.id})
    assert second_group.members == frozenset({group2_image.id})
    assert no_group_image in page.images
    assert no_group_image.id not in first_group.members and no_group_image.id not in second_group.members
    assert page.images == images[:3]
