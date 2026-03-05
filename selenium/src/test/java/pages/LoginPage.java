
package pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.FindBy;
import org.openqa.selenium.support.PageFactory;

public class LoginPage {
  private WebDriver driver;
  @FindBy(name = "username") private WebElement username;
  @FindBy(name = "password") private WebElement password;
  @FindBy(css = "button[type='submit']") private WebElement btnLogin;
  public LoginPage(WebDriver driver) { this.driver = driver; PageFactory.initElements(driver, this); }
  public void open() { driver.get("https://opensource-demo.orangehrmlive.com/"); }
  public void login(String u, String p) { username.clear(); username.sendKeys(u); password.clear(); password.sendKeys(p); btnLogin.click(); }
}
