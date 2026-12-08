cmake_minimum_required(VERSION 3.24)
project(Stage3KdeMetadataViewer VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)

find_package(Qt6 6.5 REQUIRED COMPONENTS Widgets)
find_package(KF6CoreAddons REQUIRED)
find_package(KF6I18n REQUIRED)

qt_add_executable(stage3-kde-metadata-viewer
    main.cpp
)

target_link_libraries(stage3-kde-metadata-viewer
    PRIVATE
        Qt6::Widgets
        KF6::CoreAddons
        KF6::I18n
)
