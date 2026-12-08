#include <QApplication>
#include <QLabel>
#include <QVBoxLayout>
#include <QWidget>
#include <KAboutData>
#include <KLocalizedString>

int main(int argc, char *argv[])
{
    QApplication app(argc, argv);
    KAboutData about(QStringLiteral("stage3-kde-metadata-viewer"),
                     i18n("Stage3 KDE Metadata Viewer"),
                     QStringLiteral("0.1.0"),
                     i18n("Read-only host-side viewer for ChromiumOS-stage3 metadata."),
                     KAboutLicense::GPL_V3);
    KAboutData::setApplicationData(about);

    QWidget window;
    window.setWindowTitle(i18n("ChromiumOS-stage3 — KDE Neon Reference"));
    auto *layout = new QVBoxLayout(&window);
    auto *label = new QLabel(
        i18n("Read-only integration scaffold. No source execution, builds, installs, "
             "device operations, firmware actions or signing are available."));
    label->setWordWrap(true);
    layout->addWidget(label);
    window.resize(640, 180);
    window.show();
    return app.exec();
}
