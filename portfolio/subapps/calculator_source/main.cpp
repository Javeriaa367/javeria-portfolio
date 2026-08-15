#include <QApplication>
#include <QWidget>
#include <QPushButton>
#include <QLineEdit>
#include <QVBoxLayout>
#include <QGridLayout>
#include <QString>
#include <QStringList>
#include <cmath>

class Calculator : public QWidget {
    Q_OBJECT
public:
    Calculator(QWidget *parent = nullptr) : QWidget(parent) {
        setWindowTitle("Professional Scientific Calculator");
        setStyleSheet("background-color: #FFC0CB;");

        QVBoxLayout *mainLayout = new QVBoxLayout(this);

        // Display
        display = new QLineEdit("Hey I am your calculator", this);
        display->setReadOnly(true);
        display->setAlignment(Qt::AlignCenter);
        display->setFixedHeight(50);
        display->setStyleSheet(
            "background-color: black; color: white; font-size: 18px;"
            );
        mainLayout->addWidget(display);

        // Buttons (INSIDE constructor)
        QGridLayout *grid = new QGridLayout();

        QStringList buttons = {
            "7","8","9","/","sin",
            "4","5","6","*","cos",
            "1","2","3","-","tan",
            "0",".","=","+","log",
            "C","x^2","x^3","sqrt","^"
        };

        int row = 0, col = 0;
        for (QString text : buttons) {
            QPushButton *btn = new QPushButton(text);
            btn->setFixedSize(60, 50);
            btn->setStyleSheet(
                "background-color: beige;"
                "color: #1E90FF;"
                "font-weight: bold;"
                "font-size: 16px;"
                );

            grid->addWidget(btn, row, col);
            connect(btn, &QPushButton::clicked, this,
                    [=]() { onButtonClicked(text); });

            col++;
            if (col > 4) { col = 0; row++; }
        }

        mainLayout->addLayout(grid);
    }

private slots:
    void onButtonClicked(const QString &text) {
        if (text == "C") {
            currentInput.clear();
            display->setText("Hey I am your calculator");
        }
        else if (text == "=") {
            calculateResult();
        }
        else if (text == "+" || text == "-" || text == "*" || text == "/" || text == "^") {
            firstNum = currentInput.toDouble();
            pendingOp = text;
            currentInput.clear();
        }
        else {
            currentInput += text;
            display->setText(currentInput);
        }
    }

private:
    QLineEdit *display;
    QString currentInput;
    double firstNum = 0.0;
    QString pendingOp;

    void calculateResult() {
        double secondNum = currentInput.toDouble();
        double result = 0;

        if (pendingOp == "+") result = firstNum + secondNum;
        else if (pendingOp == "-") result = firstNum - secondNum;
        else if (pendingOp == "*") result = firstNum * secondNum;
        else if (pendingOp == "/") result = secondNum != 0 ? firstNum / secondNum : 0;
        else if (pendingOp == "^") result = std::pow(firstNum, secondNum);

        display->setText(QString::number(result));
        pendingOp.clear();
    }
};

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    Calculator calc;
    calc.show();
    return app.exec();
}

#include "main.moc"


