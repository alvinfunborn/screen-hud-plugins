# Screen HUD 官方发布仓

这里维护已发布的 HTML 图层源码。用户请在 Screen HUD 的插件库里安装，或从 Releases 下载签名的 .hudplugin 文件。

## 发布

1. 用宿主 SDK 对变更的目录运行 check 和 pack，检查入口、权限和版本。
2. 在受信任的签名机用宿主仓 distribution/sign.cjs package 处理生成的文件。用本仓 check.cjs package 校验签名，第三个参数为 publisher.pub 中的公钥。
3. 标签使用 vX.Y.Z，上传文件名为 <id>-X.Y.Z.hudplugin 的发布包。
4. 将发布仓、版本、SDK、发布公钥和包内 payload 的 SHA-256 提交至 screen-hud-registry 审核。请勿把私钥、运行环境或用户数据提交到仓库。
