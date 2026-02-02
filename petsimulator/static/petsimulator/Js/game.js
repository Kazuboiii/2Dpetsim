// petsimulator/static/petsimulator/js/game.js
// Slime Arena - No separate shadows (shadows baked in PNGs)

class ArenaScene extends Phaser.Scene {
    constructor() {
        super({ key: 'ArenaScene' });
        this.mobState = 'idle';
        this.player = null;
        this.slime = null;
        this.cursors = null;
    }

    preload() {
        this.load.spritesheet('slime_attack', '/static/petsimulator/enemies/slime/Attack_body.png', { frameWidth: 64, frameHeight: 64 });
        this.load.spritesheet('slime_death', '/static/petsimulator/enemies/slime/Death_body.png', { frameWidth: 64, frameHeight: 64 });
        this.load.spritesheet('slime_hurt', '/static/petsimulator/enemies/slime/Hurt_body.png', { frameWidth: 64, frameHeight: 64 });
        this.load.spritesheet('slime_idle', '/static/petsimulator/enemies/slime/Idle_body.png', { frameWidth: 64, frameHeight: 64 });
        this.load.spritesheet('slime_run', '/static/petsimulator/enemies/slime/Run_body.png', { frameWidth: 64, frameHeight: 64 });
        this.load.spritesheet('slime_walk', '/static/petsimulator/enemies/slime/Walk_body.png', { frameWidth: 64, frameHeight: 64 });
    }

    create() {
        this.cameras.main.setBackgroundColor('#0f1a0f');

        // Animations
        this.anims.create({ key: 'slime_attack', frames: this.anims.generateFrameNumbers('slime_attack', { start: 0, end: -1 }), frameRate: 12, repeat: 0 });
        this.anims.create({ key: 'slime_death', frames: this.anims.generateFrameNumbers('slime_death', { start: 0, end: -1 }), frameRate: 10, repeat: 0 });
        this.anims.create({ key: 'slime_hurt', frames: this.anims.generateFrameNumbers('slime_hurt', { start: 0, end: -1 }), frameRate: 10, repeat: 0 });
        this.anims.create({ key: 'slime_idle', frames: this.anims.generateFrameNumbers('slime_idle', { start: 0, end: -1 }), frameRate: 8, repeat: -1 });
        this.anims.create({ key: 'slime_run', frames: this.anims.generateFrameNumbers('slime_run', { start: 0, end: -1 }), frameRate: 14, repeat: -1 });
        this.anims.create({ key: 'slime_walk', frames: this.anims.generateFrameNumbers('slime_walk', { start: 0, end: -1 }), frameRate: 10, repeat: -1 });

        // Slime
        this.slime = this.add.sprite(400, 300, 'slime_idle')
            .setScale(2.5)
            .play('slime_idle');
        
        if (this.slime) {
            this.tweens.add({ targets: this.slime,
            y: '+=20',
            duration: 800,
            yoyo: true,
            repeat: -1,
            ease: 'Sine.easeInOut' });
            this.physics.add.existing(this.slime);
            this.slime.body.setVelocity(50, 30);
        } else {
            console.error('Slime failed to create! Check preload paths.');
        }

        console.log('Slime created:', this.slime ? 'yes' : 'NO - null!');

        // 60s timer
        this.gameTimer = 60;
        this.time.addEvent({
        delay: 1000,
        callback: () => {
             this.gameTimer--;
             // Safe HUD update
            if (typeof window.updateHUD === 'function') {
             window.updateHUD(this.gameTimer || 60, this.score || 0, this.playerHealth || 100);
            } else {
            console.warn('updateHUD not ready yet - skipping HUD update');
            }
            loop: true
        }});

        this.physics.add.existing(this.slime);
        this.slime.body.setVelocity(50, 30);
        this.physics.add.existing(this.player);

        // Player placeholder
        
        this.player = this.add.rectangle(400, 400, 40, 40, 0x44ff44)
            .setOrigin(0.5)
            .setDepth(10);

        this.cursors = this.input.keyboard.createCursorKeys();
        this.input.keyboard.on('keydown-F', () => {
            this.scale.toggleFullscreen();
        });

        // Auto state change
        this.time.addEvent({
            delay: 5000,
            callback: () => {
                if (this.mobState === 'idle') {
                    this.mobState = 'run';
                    this.slime.play('slime_run');
                } else if (this.mobState === 'run') {
                    this.mobState = 'attack';
                    this.slime.play('slime_attack');
                } else {
                    this.mobState = 'idle';
                    this.slime.play('slime_idle');
                }
            },
            loop: true
        });
    }

   update() {
    // Player movement
    if (!this.slime) {
    console.warn('Slime is null in update()!');
}
    this.player.body.setVelocity(0);
    if (this.cursors.left.isDown || this.input.keyboard.addKey('A').isDown) this.player.body.velocity.x = -250;
    else if (this.cursors.right.isDown || this.input.keyboard.addKey('D').isDown) this.player.body.velocity.x = 250;
    if (this.cursors.up.isDown || this.input.keyboard.addKey('W').isDown) this.player.body.velocity.y = -250;
    else if (this.cursors.down.isDown || this.input.keyboard.addKey('S').isDown) this.player.body.velocity.y = 250;

    // Safe chase: only move if both exist
    if (this.slime && this.player && this.slime.active && this.player.active) {
        this.physics.moveToObject(this.slime, this.player, 100);
    }

    // Safe clamp: only if slime exists and is active
    if (this.slime && this.slime.active) {
        this.slime.x = Phaser.Math.Clamp(this.slime.x, 0, 800);
        this.slime.y = Phaser.Math.Clamp(this.slime.y, 0, 600);
    }

    // Safe animation switch
    if (this.slime && this.slime.active) {
        if (this.slime.body.velocity.x !== 0 || this.slime.body.velocity.y !== 0) {
            this.slime.play('slime_run', true);
            this.mobState = 'run';
        } else {
            this.slime.play('slime_idle', true);
            this.mobState = 'idle';
        }
    }
   }
}

// Phaser config (exported for game.html to use)
const config = {
    type: Phaser.AUTO,
    width: 800,
    height: 600,
    parent: 'game-container',
    physics: {
        default: 'arcade',
        arcade: { gravity: { y: 0 }, debug: false }
    },
    scene: [ArenaScene]
};